import requests

class TestPackageTracker:
    url = "http://localhost:8000"

    def test_package(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "Londrina, Paraná",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )

        assert response_post_package.status_code == 201
        package = response_post_package.json()

        package.pop("id")
        assert package == package_payload

    def test_get_package_by_id(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "Londrina, Paraná",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )

        assert response_post_package.status_code == 201
        package_id = response_post_package.json().pop("id")

        response_get_package = requests.get(
            url=f"{self.url}/packages/{package_id}",
            headers={}
        )

        assert response_get_package.status_code == 200
        package = response_get_package.json()
        package.pop("id")

        assert package == package_payload

    def test_update_package(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "Londrina, Paraná",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )

        assert response_post_package.status_code == 201
        package_id = response_post_package.json().pop("id")

        update_package_payload = {
            "status": "shipped"
        }

        response_update_package = requests.put(
            url=f"{self.url}/packages/{package_id}",
            headers={},
            json=update_package_payload
        )

        assert response_update_package.status_code == 200
        package = response_update_package.json()
        
        assert package["status"] == "shipped"

    def test_delete_package(self):
        package_payload = {
            "shipping_date": "2004-01-27",
            "status": "testing",
            "destination": "Londrina, Paraná",
            "weight": 17
        }

        response_post_package = requests.post(
            url=f"{self.url}/packages",
            headers={},
            json=package_payload
        )

        assert response_post_package.status_code == 201
        package_id = response_post_package.json().pop("id")

        response_delete_package = requests.delete(
            url=f"{self.url}/packages/{package_id}",
            headers={}
        )

        assert response_delete_package.status_code == 204

        response_delete_package = requests.get(
            url=f"{self.url}/packages/{package_id}",
            headers={}
        )

        assert response_delete_package.status_code == 404
