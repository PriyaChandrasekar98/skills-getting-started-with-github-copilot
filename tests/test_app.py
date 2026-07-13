from uuid import uuid4

from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_unregister_participant_from_activity():
    # Arrange
    email = f"{uuid4().hex}@example.com"
    activity_name = "Chess Club"

    # Act: sign up the participant
    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")

    # Assert: signup succeeds
    assert signup_response.status_code == 200

    # Act: unregister the participant
    unregister_response = client.delete(f"/activities/{activity_name}/unregister?email={email}")

    # Assert: unregister succeeds and the participant is removed
    assert unregister_response.status_code == 200

    activities_response = client.get("/activities")
    assert activities_response.status_code == 200

    activity = activities_response.json()[activity_name]
    assert email not in activity["participants"]
