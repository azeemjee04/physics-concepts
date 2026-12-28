// "Kaise chalayein?" opens by itself on the first visit only, never inside a worksheet
{const d=document.getElementById('help'),K='help-'+d.dataset.k;document.getElementById('hb').onclick=()=>d.showModal();d.onclick=e=>{if(e.target==d)d.close()};try{if(self==top&&!localStorage.getItem(K)){localStorage.setItem(K,'1');d.showModal()}}catch{}}
