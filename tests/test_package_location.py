import requests

class TestPackageLocation:
    url = "http://localhost:8000"

    def test_package_location(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "University of Illinois, IL",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )
        assert response_post_package.status_code == 201
        package_id = response_post_package.json().pop("id")

        package_location_payload = {
            "location": "São Paulo, São Paulo",
            "registration_date": "2022-03-06"
        }

        response_post_package_location_payload = requests.post(
            url=f"{self.url}/packages/{package_id}/location",
            headers={},
            json=package_location_payload
        )
        assert response_post_package_location_payload.status_code == 201

        package_location = response_post_package_location_payload.json()
        package_location.pop("id")
        package_location.pop("package_id")
        assert package_location == package_location_payload

    def test_package_location_list(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "University of Illinois, IL",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )
        assert response_post_package.status_code == 201
        package_id = response_post_package.json().pop("id")
        
        package_locations = []

        package_location_payload = {
            "location": "São Paulo, São Paulo",
            "registration_date": "2022-03-06"
        }

        response_post_package_location = requests.post(
            url=f"{self.url}/packages/{package_id}/location",
            headers={},
            json=package_location_payload
        )
        assert response_post_package_location.status_code == 201

        package_locations.append(response_post_package_location.json())

        package_location_payload = {
            "location": "Orlando, FL",
            "registration_date": "2025-05-31"
        }

        response_post_package_location = requests.post(
            url=f"{self.url}/packages/{package_id}/location",
            headers={},
            json=package_location_payload
        )
        assert response_post_package_location.status_code == 201

        package_locations.append(response_post_package_location.json())

        package_location_payload = {
            "location": "Urbana-Champaign, IL",
            "registration_date": "2025-06-09"
        }

        response_post_package_location = requests.post(
            url=f"{self.url}/packages/{package_id}/location",
            headers={},
            json=package_location_payload
        )
        assert response_post_package_location.status_code == 201

        package_locations.append(response_post_package_location.json())

        response_get_list_package_locations = requests.get(
            url=f"{self.url}/packages/{package_id}/location_history",
            headers={}
        )
        assert response_get_list_package_locations.status_code == 200

        assert len(response_get_list_package_locations.json()) == 3

        for i, package_location in enumerate(response_get_list_package_locations.json()):
            package_location.pop("id")
            package_locations[i].pop("id")

            assert package_location == package_locations[i]
