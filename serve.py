from starlette.staticfiles import StaticFiles
import uvicorn

uvicorn.run(StaticFiles(directory="site", html=True), host="127.0.0.1", port=4098)
