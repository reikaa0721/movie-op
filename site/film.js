const one = s => document.querySelector(s)
const video = one("video"), audio = one("audio"), poster = one("#poster")
poster.hidden = false
one("#play").onclick = async () => {
  poster.hidden = true
  video.focus()
  try {await video.play()} catch {one('#error').hidden = false}
}
video.onplay = () => audio.pause()
audio.onplay = () => video.pause()
video.onended = () => {poster.hidden = false}
document.addEventListener("keydown", e => {
  if (!poster.hidden || e.target===audio || e.target===video) return
  if (e.key===" ") {e.preventDefault();video.paused?video.play():video.pause()}
  if (e.key==="f") document.fullscreenElement?document.exitFullscreen():video.requestFullscreen()
  if (e.key==="ArrowRight") video.currentTime+=5
  if (e.key==="ArrowLeft") video.currentTime-=5
})
