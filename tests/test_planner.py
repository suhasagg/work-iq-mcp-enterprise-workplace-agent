from app.planner import planner
def test_email_calendar():
    p=planner.compile("Read my email and calendar")
    assert {"email","calendar","verify"} <= {x.id for x in p.tasks}
def test_send_is_action():
    p=planner.compile("send an email")
    assert next(x for x in p.tasks if x.id=="email").operation=="action"
