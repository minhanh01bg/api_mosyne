git pull
docker stop api_mosyne
docker rm api_mosyne
docker build -t api_mosyne .
docker run -d -p 8000:8000 --name api_mosyne --restart always api_mosyne
