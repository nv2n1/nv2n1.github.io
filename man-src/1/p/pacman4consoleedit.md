---
title: "pacman4consoleedit(1)"
name: "pacman4consoleedit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pacman4consoleedit/"
description: "pacman4consoleedit – editor to make pacman4console mazes"
---

<p><b>pacman4consoleedit </b>- editor to make pacman4console mazes <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>     pacman4consoleedit &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>pacman4consoleedit</b>.</p>
<p><b>pacman4consoleedit</b> is an editor used to make new pacman4console mazes.</p> <h2>EDITOR KEYS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Insert space (way)</dd> 
<dt><b>1</b></dt> 
<dd>Insert wall</dd> 
<dt><b>2</b></dt> 
<dd>Insert pill</dd> 
<dt><b>3</b></dt> 
<dd>Insert vitamin</dd> 
<dt><b>4</b></dt> 
<dd>Insert an exit for fantasms</dd> 
<dt><b>5</b></dt> 
<dd>Change position of the red fantasm</dd> 
<dt><b>6</b></dt> 
<dd>Change position of the cyan fantasm</dd> 
<dt><b>7</b></dt> 
<dd>Change position of the magenta fantasm</dd> 
<dt><b>8</b></dt> 
<dd>Change position of the orange fantasm</dd> 
<dt><b>9</b></dt> 
<dd>Change position of the Pacman</dd> 
<dt><b>f</b></dt> 
<dd>Change all spaces to pills</dd> 
<dt><b>c</b></dt> 
<dd>Change all pills to spaces</dd> 
<dt><b>q</b></dt> 
<dd>Save and exit</dd>
</dl> <h2>MAZE FILE LOCATION</h2>
<p>The maze files are localized at /usr/share/pacman4console/Levels.</p> <h2>TIPS</h2>
<ul> <li>The spawning wall is a wall that the ghosts can go through but Pacman cannot. These can be used to make levels REALLY difficult. Check level 09.</li> <li>Borders shouldn't need to be used, but give it a more Pacman-like feel. If a ghost or Pacman are able to reach the very edge of the board, he will be teleported to the opposite side of the level, both X and Y just like in the regular game.</li> <li>See any included level__.dat file for examples.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>pacman4console</b>(6)</p> <h2>AUTHOR</h2>
<p>pacman4console was written by Michael Billars (aka Dr. Mike) and is available at https://sites.google.com/site/doctormike/pacman.html.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@eriberto.pro.br&gt; for the Debian project (but may be used by others).</p>
