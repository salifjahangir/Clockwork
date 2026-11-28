from core.scheduler import build_schedule


def add_topic(conn, title, notes, learned_on, span_months):
    revision_schedule = build_schedule(learned_on, span_months)

    with conn:
        topic_cursor = conn.execute('''
                            INSERT INTO topics (title, notes, learned_date, span)
                            VALUES (?,?,?,?)''', 
                            (title, notes, learned_on.isoformat(), span_months)
                            )
        topic_id = topic_cursor.lastrowid

        for interval, due in revision_schedule:
            conn.execute('''
                INSERT INTO revisions (topic_id, interval, org_due_date, cur_due_date)               
                VALUES (?,?,?,?)''', 
                (topic_id, interval, due.isoformat(), due.isoformat())
                )

    return topic_id


def get_due_today(conn, today):

    due_cursor = conn.execute('''
                    SELECT topics.title, revisions.*
                    FROM revisions
                    JOIN topics ON topics.id = revisions.topic_id
                    WHERE revisions.status = 'pending' AND revisions.cur_due_date = ?
                    ORDER BY topics.title          
                ''',
                    (today.isoformat(),)
                )

    due_row_list = due_cursor.fetchall()
    return due_row_list


def get_overdue(conn, today):

    overdue_cursor = conn.execute('''
                        SELECT topics.title, revisions.*
                        FROM revisions
                        JOIN topics on topics.id = revisions.topic_id
                        WHERE revisions.status = 'pending' AND revisions.cur_due_date < ?
                        ORDER BY revisions.cur_due_date
                        ''',
                            (today.isoformat(),)
                    )

    overdue_row_list = overdue_cursor.fetchall()
    return overdue_row_list


def complete_revision(conn, revision_id, completed_on, recall_score):

    with conn:
        complete_cursor = conn.execute('''
                            UPDATE revisions
                            SET status = 'completed', completed_date = ?, recall_score = ?
                            WHERE id = ? AND status = 'pending'
                        ''',
                            (completed_on.isoformat(), recall_score, revision_id)
                        )

        if complete_cursor.rowcount == 0:
            raise ValueError("No revision was updated")


def reschedule_revision(conn, revision_id, new_date):

    with conn:
        conn.execute('''
            UPDATE revisions
            SET cur_due_date = ?, reschedule_count = reschedule_count + 1
            WHERE id = ? AND status = 'pending'
        ''',
            (new_date.isoformat(), revision_id)

        )
