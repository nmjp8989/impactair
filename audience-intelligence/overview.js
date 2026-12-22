const menu = document.querySelector('.mobile');
const links = document.querySelector('#links');
function toggle(open) {
  links.classList.toggle('open',open);
  menu.setAttribute('aria-expanded',String(open));
  menu.querySelector('use').setAttribute('href',open?'#X':'#Menu');
}
document.addEventListener('click',event=>toggle(menu.contains(event.target)&&!links.classList.contains('open')));
document.addEventListener('keydown',event=>{
  if(event.key==='Escape'&&links.classList.contains('open')) {toggle(false);menu.focus()}
});
function currentSection(){
  const active=['how','features','overview'].find(id=>document.getElementById(id).getBoundingClientRect().top<innerHeight*.32)||'overview';
  for(const link of links.querySelectorAll('a')){
    if(link.hash==='#'+active) link.setAttribute('aria-current','location');
    else link.removeAttribute('aria-current');
  }
}
window.addEventListener('scroll',currentSection,{passive:true});
currentSection();
