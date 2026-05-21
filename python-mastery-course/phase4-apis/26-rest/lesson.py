# ============================================================
# TOPIC 26: REST APIs — Design and Implementation
# ============================================================
# REST (Representational State Transfer) is the standard
# architecture for web APIs. Understanding REST is essential
# for building and consuming APIs.
# ============================================================

# ------------------------------------------------------------
# 26.1 REST PRINCIPLES
# ------------------------------------------------------------
#
# 1. Resources: Everything is a resource (users, posts, etc.)
# 2. HTTP Methods: Use standard methods (GET, POST, PUT, DELETE)
# 3. Stateless: Each request contains all needed information
# 4. URLs: Resources are identified by URLs
#
# URL Design:
# /users           → Collection of users
# /users/123       → Specific user
# /users/123/posts → Posts by user 123
#
# HTTP Methods:
# GET    → Read (safe, idempotent)
# POST   → Create (not idempotent)
# PUT    → Update/Replace (idempotent)
# PATCH  → Partial Update
# DELETE → Delete (idempotent)
#
# Status Codes:
# 200 OK                  → Success
# 201 Created             → Resource created
# 204 No Content          → Success, no body
# 400 Bad Request         → Client error
# 401 Unauthorized        → Authentication required
# 403 Forbidden           → Not allowed
# 404 Not Found           → Resource doesn't exist
# 409 Conflict            → Resource conflict
# 422 Unprocessable       → Validation error
# 500 Internal Error      → Server error

# ------------------------------------------------------------
# 26.2 COMPLETE REST API
# ------------------------------------------------------------

# Save as rest_api.py:

"""
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum

app = FastAPI(title="Blog API", version="1.0.0")

# Models:
class PostStatus(str, Enum):
    draft = "draft"
    published = "published"
    archived = "archived"

class CommentCreate(BaseModel):
    author: str = Field(..., min_length=1, max_length=100)
    content: str = Field(..., min_length=1, max_length=1000)

class Comment(CommentCreate):
    id: int
    post_id: int
    created_at: datetime

class PostCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    tags: List[str] = []
    status: PostStatus = PostStatus.draft

class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    tags: Optional[List[str]] = None
    status: Optional[PostStatus] = None

class Post(PostCreate):
    id: int
    author: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    comments: List[Comment] = []

# Database:
posts_db = {}
comments_db = {}
post_counter = 0
comment_counter = 0

# Posts endpoints:
@app.post("/posts/", response_model=Post, status_code=201)
def create_post(post: PostCreate, author: str = "Anonymous"):
    global post_counter
    post_counter += 1

    new_post = {
        "id": post_counter,
        "title": post.title,
        "content": post.content,
        "tags": post.tags,
        "status": post.status,
        "author": author,
        "created_at": datetime.now(),
        "updated_at": None,
        "comments": []
    }
    posts_db[post_counter] = new_post
    return new_post

@app.get("/posts/", response_model=List[Post])
def list_posts(
    status: Optional[PostStatus] = None,
    tag: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    posts = list(posts_db.values())

    if status:
        posts = [p for p in posts if p["status"] == status]
    if tag:
        posts = [p for p in posts if tag in p["tags"]]

    return posts[skip:skip+limit]

@app.get("/posts/{post_id}", response_model=Post)
def get_post(post_id: int):
    if post_id not in posts_db:
        raise HTTPException(status_code=404, detail="Post not found")
    return posts_db[post_id]

@app.put("/posts/{post_id}", response_model=Post)
def update_post(post_id: int, post_update: PostUpdate):
    if post_id not in posts_db:
        raise HTTPException(status_code=404, detail="Post not found")

    post = posts_db[post_id]
    if post_update.title is not None:
        post["title"] = post_update.title
    if post_update.content is not None:
        post["content"] = post_update.content
    if post_update.tags is not None:
        post["tags"] = post_update.tags
    if post_update.status is not None:
        post["status"] = post_update.status
    post["updated_at"] = datetime.now()

    return post

@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post_id: int):
    if post_id not in posts_db:
        raise HTTPException(status_code=404, detail="Post not found")
    del posts_db[post_id]

# Comments endpoints:
@app.post("/posts/{post_id}/comments/", response_model=Comment, status_code=201)
def create_comment(post_id: int, comment: CommentCreate):
    if post_id not in posts_db:
        raise HTTPException(status_code=404, detail="Post not found")

    global comment_counter
    comment_counter += 1

    new_comment = {
        "id": comment_counter,
        "post_id": post_id,
        "author": comment.author,
        "content": comment.content,
        "created_at": datetime.now()
    }
    comments_db[comment_counter] = new_comment
    posts_db[post_id]["comments"].append(new_comment)
    return new_comment

@app.get("/posts/{post_id}/comments/", response_model=List[Comment])
def list_comments(post_id: int):
    if post_id not in posts_db:
        raise HTTPException(status_code=404, detail="Post not found")
    return posts_db[post_id]["comments"]
"""

# ------------------------------------------------------------
# 26.3 CONSUMING REST APIs
# ------------------------------------------------------------

import requests

class RESTClient:
    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()

    def list_resource(self, resource, params=None):
        response = self.session.get(f"{self.base_url}/{resource}", params=params)
        response.raise_for_status()
        return response.json()

    def get_resource(self, resource, resource_id):
        response = self.session.get(f"{self.base_url}/{resource}/{resource_id}")
        response.raise_for_status()
        return response.json()

    def create_resource(self, resource, data):
        response = self.session.post(f"{self.base_url}/{resource}", json=data)
        response.raise_for_status()
        return response.json()

    def update_resource(self, resource, resource_id, data):
        response = self.session.put(f"{self.base_url}/{resource}/{resource_id}", json=data)
        response.raise_for_status()
        return response.json()

    def delete_resource(self, resource, resource_id):
        response = self.session.delete(f"{self.base_url}/{resource}/{resource_id}")
        response.raise_for_status()
        return True

# Usage:
# client = RESTClient("http://localhost:8000")
# posts = client.list_resource("posts")
# post = client.create_resource("posts", {"title": "Hello", "content": "World"})
# client.update_resource("posts", 1, {"title": "Updated"})
# client.delete_resource("posts", 1)
