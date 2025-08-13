from typing import List,Optional
from app import schemas,models,oauth2
from sqlalchemy.orm import Session
from fastapi import Depends,status,Response,HTTPException,APIRouter
from app.database import get_db
from sqlalchemy import func

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)

@router.get("/",response_model=List[schemas.PostOut])
# @router.get("/")
def get_posts(db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:Optional[str]=""):
    # SELECT posts.*,COUNT(votes.post_id) AS votes FROM posts LEFT JOIN votes ON posts.id=votes.post_id GROUP BY posts.id;
    results=(db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote,models.Post.id==models.Vote.post_id,isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all())
    # cursor.execute(""" SELECT * FROM posts""")
    # posts = cursor.fetchall()
    return results

@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def create_posts(post:schemas.PostCreate,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    new_post=models.Post(owner_id=current_user.id,**dict(post))
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    # cursor.execute("""INSERT INTO posts (title,content,published) VALUES (%s ,%s,%s) RETURNING *""",(post.title,post.content,post.published))
    # new_post=cursor.fetchone()
    # conn.commit()
    return new_post

@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id:int,response:Response,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user),limit:int=10,skip:int=0,search:str=""):
    # post = db.query(models.Post).filter(models.Post.id==id).first()
    post = (db.query(models.Post,func.count(models.Vote.post_id).label("votes")).join(models.Vote,models.Post.id==models.Vote.post_id,isouter=True).group_by(models.Post.id).filter(models.Post.title.contains(search)).filter(models.Post.id==id).limit(limit).offset(skip).first())
    # cursor.execute("""SELECT * FROM posts WHERE id= %s""",(str(id)))
    # post = cursor.fetchone()
    if not post:
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {"detail":f"post with id {id} is not found."}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"post with id {id} is not found.")
    return post
    
@router.delete("/{id}",response_model=schemas.PostResponse)
def delete_post(id:int,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    deleted_post = db.query(models.Post).filter(models.Post.id ==id)
    # cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id)))
    # deleted_post = cursor.fetchone()
    # conn.commit()
    if not deleted_post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id : {id} does not exist.")

    if deleted_post.first().owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not authenticated to perform requested action")    

    deleted_post.delete(synchronize_session=False)   
    db.commit() 
    return Response(status_code=status.HTTP_204_NO_CONTENT)
    
@router.put("/{id}",response_model=schemas.PostResponse)    
def Update_post(id:int,post:schemas.PostCreate,db:Session=Depends(get_db),current_user:int=Depends(oauth2.get_current_user)):
    updated_post = db.query(models.Post).filter(models.Post.id==id)
    # cursor.execute("""UPDATE posts SET title=%s,content=%s,published=%s WHERE id = %s RETURNING *""",(post.title,post.content,post.published,(str(id))))
    # updated_post=cursor.fetchone()
    # conn.commit()
    if not updated_post.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id : {id} does not exist.")

    if updated_post.first().owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not authenticated to perform requested action")    
            
    updated_post.update(dict(post),synchronize_session=False)  
    db.commit()  
    return updated_post.first()