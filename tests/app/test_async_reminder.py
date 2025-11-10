from app.services import send_booking_reminder_email


def test_async_booking_notification():
    result = send_booking_reminder_email.apply(args=[42]).get()
    assert 'Reminder for booking' in result
