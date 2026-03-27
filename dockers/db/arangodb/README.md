#Important Note : You need to have docker installed.

1. Run the following command: docker run -e ARANGO_ROOT_PASSWORD=password -p 8529:8529 -d --name arangodb arangodb/arangodb:latest
2. Verify its running : docker ps
3. Open a browser a visit : http://localhost:8529/ 
4. Log in with the "root" user and the specified "ARANGO_ROOT_PASSWORD" if you have not changed anything it should be "password"
