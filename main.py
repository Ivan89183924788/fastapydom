from datetime import datetime
from email.policy import default


from fastapi import FastAPI, Path, Query, Body,Header,Cookie
from fastapi.encoders import jsonable_encoder
from fastapi.openapi.utils import status_code_ranges
from starlette import status
from starlette.responses import HTMLResponse, JSONResponse, Response, PlainTextResponse, RedirectResponse, FileResponse
from starlette.staticfiles import StaticFiles

from schemas.person_schemas import Person

app = FastAPI()
# @app.get("/")
# def read_root():
#     html_content="<h1>Hello FastApi</h1>"
#     return HTMLResponse(content=html_content)

# @app.get("/")
# def read_root():
#     return {"message":"Hello world"}

# @app.get("/")
# def root():
#     data={"message":"Hello Aboba.COM"}
#     json_data=jsonable_encoder(data)
#     return JSONResponse(content=json_data)
# @app.get("/about")
# def get_about():
#     return {"message":"0 сайте"}

# @app.get("/contact")
# def contact():
#     data="Вы попали на страницу контакты"
#     return Response(content=data,media_type="text/plain")

# @app.get("/")
# def root():
#     data="Вы попали на страницу gggg контакты"
#     return PlainTextResponse(content=data)

# @app.get("/text",response_class=PlainTextResponse)
# def root_text():
#
#     return "Hello METANIT.COM"

# @app.get("/html",response_class=HTMLResponse)
# def root():
#
#     return "<h3>Hello root</h3>"

# @app.get("/users/{id}")
# def get_user(id:int):
#     return {"id_users":id}
#
# @app.get("/users/{name}/{age}")
# def users(name,age):
#     return {"users_name":name,"user_age":age}
#
# @app.get("/users/{name}-{age}")
# def users(name,age):
#     return {"users_name":name,"user_age":age}
#
# @app.get("/users/admin")
# def get_admin():
#     return {"Hello":"Admin"}

# @app.get("/users/{name}")
# def get_users(name:str):
#     return {"users_name":name}

# @app.get("/users/{age}")
# def get_users(age):
#     return {"users_age":age}

# @app.get("/users/{age}")
# def get_users(age:int):
#     return {"users_age":age}
#
# @app.get("/users/{name}")
# def get_users(name:str=Path(min_length=3,max_length=20)):
#     return {"name":name}
#
# @app.get("/users/{name}/{age}")
# def get_users1(name:str=Path(min_length=3,max_length=20),
#               age:int=Path(ge=18,lt=111)):
#     return {"name":name,"age":age}

# # применение регулярного выражения
# @app.get("/users/{phone}")
# def get_admin(phone:str=Path(pattern=r"^\d{11}$")):
#     return {"phone":phone}
# #
# применение регулярного выражения
# @app.get("/users/{mail}")
# def get_admin(mail:str=Path(pattern=r"^\S+@\S+\.\S+$")):
#     return {"mail":mail}

# @app.get("/users/add")
# def get_admin(name,age):
#     return {"user_name":name,"user_age":age}


# @app.get("/users")
# def get_model(name:str,age:int=18):
#     return {"user_name":name,"user_age":age}

# @app.get("/categories/{category_id}/products")
# def get_admin(category_id:int):
#     categories = [
#         {"id": 1, "name": "hleb"},
#         {"id": 2, "name": "eda"},
#         {"id": 3, "name": "voda"}
#     ]
#     return {
#         "category_id": category_id,
#         "categories": categories[category_id-1]
#     }
# #
# @app.get("/users")
# def users(name:str=Query(min_length=3,max_length=20)):
#     return {"name":name}
#
# @app.get("/users")
# def users(name:str=Query(default="Undefinded",min_length=2)):
#
#     return {"name":name}


# @app.get("/users")
# def users(name: str| None= Query(default=None, min_length=2)):
#     if name==None:
#         return  {"name":"Undefined"}
#     else:
#         return {"name": name}

# @app.get("/users")
# def users(people:list[str]=Query()):
#     return {"people":people}

# @app.get("/users")
# def users(pe:list[int]=Query()):
#     return {"people":pe}

# @app.get("/users/{name}")
# def users(name:str=Path(min_length=3,max_length=20),
#           age:int=Query(ge=18,lt=111)):
#     return {"name":name,"age":age}

# @app.get("/notfound",status_code=404)
# def notfound():
#     return {"message":"Resource Not Found"}
#
# @app.get("/notfound",status_code=404)
# def notfound():
#     return JSONResponse(content={"message":"Resou Not Found"},status_code=404)

# @app.get("/users/{id}",status_code=200)
# def users(response:Response,id:int=Path()):
#     if id<1:
#         response.status_code=400
#         return {"message":"Incorrect Data"}
#     return {"message":f"id={id}"}

# products=[{"id":1,"name":"Product1","category":"Category1"},
#           {"id":2,"name":"Product2","category":"Category2"},
#           {"id":3,"name":"Product3","category":"Category3"}]
#
# @app.get("/products/{product_id}")
# def read_product(response: Response,product_id:int= Path()):
#     for product in products:
#         if product["id"] == product_id:
#             response.status_code = status.HTTP_200_OK
#             return {"product":product}
#     response.status_code = status.HTTP_404_NOT_FOUND
#     return {"product":"NOT FOUND"}



#
# @app.get("/old")
# def new():
#     return  RedirectResponse("/new")
#
# @app.get("/new")
# def new():
#     return  PlainTextResponse("Новая страница2")


#
# @app.get("/old",response_class=RedirectResponse)
# def old():
#     return "https://www.google.com/"
#
# @app.get("")
# def new():
#     return PlainTextResponse("Новая страница")
#
# @app.get("/old", response_class=RedirectResponse,
# status_code=status.HTTP_302_FOUND)
# # #
#
# def old():
#     return "/new"
#
#
# @app.get("/new")
# def new():
#     return PlainTextResponse("Новая страница")

#
# app.mount("/static",StaticFiles(directory="public",html=True))
# app.mount("/static",StaticFiles(directory="public",html=True))
# #
# @app.post("/hello")
# def hello(data=Body()):
#     name=data["name"]
#     post=data["post"]
#     age=data["age"]
#     return {"message":f" Ваше имя {name},ваша почта {post},"
#                       f"ваш возраст-{age}"}
#
# @app.post("/hello")
# def hello(name=Body(embed=True)):
#     # name=data["name"]
#     # post=data["post"]
#     # age=data["age"]
#     return {"message":f" Ваше имя {name}"}

#
# @app.get("/")
# def new():
#     return FileResponse("public/index.html")

# @app.post("/hello")
# def hello(person:Person):
#     if person.age==None:
#         return {"message":f"{person.name}"}
#     else:
#         return {"message":f"{person.name} is {person.age}"}

# @app.post("/hello")
# def hello(person:list[Person]):
#     return {"message":person}

# @app.post("/hello")
# def hello(person:list[Person]):
#     return {"message":f"Hello,{person.name}!Language:{person.language}"}

# @app.get("/")
# def new():
#     data="Hello World"
#     return  Response(content=data,media_type="text/html",
#                      headers={"Secret-Code":"123456789"})
#
# @app.post("/hello")
# def hello(person:list[Person]):
#     return {"message":f"Hello,{person.name}!"
#                       f"Language:{person.company.name}"}

# @app.get("/")
# def root(response:Response):
#     response.headers["Secret-code"]="123459"
#     return {"message":"Hello METANIT.COM"}

# @app.get("/")
# def root(user_agent:str=Header()):
#
#     return {"User-Agent":user_agent}

# @app.get("/")
# def root(secret_code:str|None=Header(default=None)):
#
#     return {"Secret-Code":secret_code}

# @app.get("/")
# def root(response:Response):
#     now=datetime.now()
#     response.set_cookie(key="last_vizit",value=now)
#
#     return {"message":"куки установлены"}
# #
# @app.get("/")
# def root():
#     now=datetime.now()
#     response=JSONResponse(content={"message":"куки установлены"})
#     response.set_cookie(key="last_vizit",value=now)
#     return response
#
# @app.get("/")
# def root(last_vizit=Cookie):
#
#
#     return {"last_vizit":last_vizit}

@app.get("/")
def root(last_vizit:str|None=Cookie(default=None)):
    if last_vizit==None:
        return {"message":"Это ваш первый сайт"}
    else:
        return {"message":"2vizit"}


    return {"last_vizit":last_vizit}