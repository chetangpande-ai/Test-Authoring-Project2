public class SampleApiTest {
    @Test
    public void createUserSuccess() {
        given()
            .log().all()
            .contentType(ContentType.JSON)
            .body("{\"name\":\"John\",\"email\":\"john@test.com\"}")
        .when()
            .post("/users")
        .then()
            .log().all()
            .statusCode(201);
    }
}
