import {cpSync,statSync} from "node:fs"
for(const file of ['index.html','poster.jpg','film.js','film.css','sunrise.mp4','score.m4a']){
 if(statSync('site/'+file).size===0)throw new Error(file)
}
cpSync('site','dist',{recursive:true})
