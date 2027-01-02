---
title: "trackgen(6)"
name: "trackgen"
section: "6"
letter: "t"
url: "/docs/linux/man/6-trackgen/"
description: "trackgen – Terrain generator for tracks"
---

<p>trackgen – Terrain generator for tracks</p> <h2>SYNTAX</h2>
<p>trackgen -c category -n name [-a] [-m] [-s] [-S] [-E &lt;n&gt; [-H &lt;nb&gt;]]</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>This manual describes the Ac3d compiler application that is shipped with the game TORCS.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c <i>category</i></b></dt> 
<dd>track category (road, oval, dirt...)</dd> 
<dt><b>-n <i>name</i></b></dt> 
<dd>track name</dd> 
<dt><b>-b</b></dt> 
<dd>draw bump track</dd> 
<dt><b>-B</b></dt> 
<dd>Don't use terrain border (relief supplied int clockwise, ext CC)</dd> 
<dt><b>-a</b></dt> 
<dd>draw all (default is track only)</dd> 
<dt><b>-s</b></dt> 
<dd>split the track and the terrain</dd> 
<dt><b>-S</b></dt> 
<dd>split all</dd> 
<dt><b>-E <i>&lt;n&gt;</i></b></dt> 
<dd>save elevation file n</dd>
</dl> <dl> 
<dt>0: all elevatation files</dt> 
 
<dt>1: elevation file of terrain + track</dt> 
 
<dt>2: elevation file of terrain with track white</dt> 
 
<dt>3: track only</dt> 
 
<dt>4: track elevations with height steps</dt> 

</dl> <dl> 
<dt><b>-H <i>&lt;nb&gt;</i></b></dt> 
<dd>nb of height steps for 4th elevation file [30]</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>torcs</b>(6)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Rudy Godoy &lt;rudy@kernel-panik.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
