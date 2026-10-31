#!/usr/bin/env python3
"""Illustrative composition only: not a GNOME screenshot."""
from pathlib import Path
from html import escape
root=Path(__file__).resolve().parent.parent
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000"><title>Oxocarbon — composição ilustrativa, não captura de tela</title><rect width="1600" height="1000" fill="#161616"/>']
def rect(x,y,w,h,c,r=0): parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def text(x,y,s,size=15,c='#ffffff',weight=400,mono=False):
 parts.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" font-family="{("monospace" if mono else "sans-serif")}">{escape(s)}</text>')
parts.append('<path d="M720 1000 1300 0H1600V1000Z" fill="#202020"/><path d="M1000 1000 1577 0" stroke="#393939" fill="none"/>')
rect(0,0,1600,38,'#161616'); text(24,25,'● ● ●',13); text(719,25,'30 out   04:30',14); text(1450,25,'◉   ▰   ⏻',15)
text(80,130,'OXOCARBON',13,'#dde1e6',600); text(80,178,'Menos ruído. Mais foco.',38,'#ffffff',600)
text(80,213,'GNOME 50 · superfícies escuras · destaque do sistema',16,'#dde1e6')
# File manager composition
rect(80,268,930,600,'#000000',16); rect(80,260,930,600,'#262626',16)
rect(80,260,930,58,'#393939',16); rect(80,292,930,26,'#393939')
text(105,296,'‹    ›',22); text(455,296,'Arquivos',16,'#ffffff',600); text(948,296,'⌕   ×',19)
rect(80,318,205,526,'#161616'); rect(80,827,205,33,'#161616',16)
for i,label in enumerate(['Início','Documentos','Downloads','Imagens','Música','Lixeira']):
 y=363+i*49
 if i==0: rect(92,y-26,181,39,'#393939',8)
 text(113,y,'▱',19,'#dde1e6'); text(146,y,label,15,'#ffffff' if i==0 else '#dde1e6')
text(318,361,'Início',23,'#ffffff',600)
for i,label in enumerate(['Documentos','Projetos','Downloads','Imagens','Música','Vídeos']):
 x=335+(i%3)*216;y=417+(i//3)*150
 parts.append(f'<path d="M{x} {y+10}v-12h38l12 12h42v62h-92Z" fill="#6f6f6f"/><path d="M{x} {y+16}h92v56h-92Z" fill="#dde1e6"/>')
 text(x+3,y+103,label,14,'#dde1e6')
# Terminal overlay
rect(667,597,660,329,'#000000',14); rect(667,590,660,329,'#161616',14)
rect(667,590,660,48,'#393939',14); rect(667,617,660,21,'#393939')
text(690,621,'Ptyxis',15,'#ffffff',600); text(1236,621,'—   □   ×',15)
text(693,675,'~/Code/Oxocarbon-Theme',15,'#dde1e6',mono=True)
text(693,712,'❯ git status',16,'#ffffff',mono=True)
text(693,750,'On branch main',15,'#dde1e6',mono=True)
text(693,786,'nothing to commit, working tree clean',15,'#42be65',mono=True)
text(693,834,'❯',17,'#33b1ff',mono=True);rect(716,819,9,19,'#6f6f6f')
for i,c in enumerate(['#262626','#ee5396','#42be65','#ffe97b','#33b1ff','#ff7eb6','#3ddbd9','#dde1e6']):rect(693+i*28,870,28,14,c)
# Quick settings composition
rect(1090,72,450,439,'#262626',20)
text(1118,113,'Configurações rápidas',17,'#ffffff',600);text(1478,113,'⏻',20)
for i,(label,status) in enumerate([('Wi-Fi','Conectado'),('Bluetooth','Desligado'),('Modo escuro','Ativo'),('Modo avião','Desligado')]):
 x=1110+(i%2)*207;y=139+(i//2)*105
 rect(x,y,195,91,'#393939',12)
 text(x+17,y+34,label,16,'#ffffff',600);text(x+17,y+62,status,13,'#dde1e6')
 if i in (0,2):rect(x+17,y+77,33,3,'#3584e4',1)
text(1115,393,'Volume',13,'#dde1e6');rect(1115,413,399,5,'#393939',2);rect(1115,413,256,5,'#3584e4',2)
text(1115,455,'Brilho',13,'#dde1e6');rect(1115,475,399,5,'#393939',2);rect(1115,475,315,5,'#3584e4',2)
text(80,959,'COMPOSIÇÃO ILUSTRATIVA · não é uma captura de GNOME instalado',12,'#dde1e6')
parts.append('</svg>')
(root/'preview/design.svg').write_text('\n'.join(parts))
