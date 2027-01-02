---
title: "ewtools-maputil(1)"
name: "ewtools-maputil"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-maputil/"
description: "ewtools-maputil – utiltiy for working with Quake MAP files"
---

<p>ewtools-maputil – utiltiy for working with Quake MAP files</p>
<p>maputil - utiltiy for working with Quake MAP files</p> <h2>SYNOPSIS</h2>
<pre><code>maputil MAPFILE [OPTION]...</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>--script &lt;path to Lua script file&gt;</b></dt> 
<dd>execute the given Lua script.</dd>
</dl><dl> 
<dt><b>--query \&quot;&lt;Lua expression&gt;\&quot;</b></dt> 
<dd>perform a query on entities and print out matching results. see docs for more details on globals. note that query has the same access as script but is more suitable for small read-only operations.</dd>
</dl><dl> 
<dt><b>--strip_extended_info</b></dt> 
<dd>removes extended Quake II/III information on faces.</dd>
</dl><dl> 
<dt><b>--convert &lt;quake | valve | etp | bp&gt;</b></dt> 
<dd>convert the current map to the given format.</dd>
</dl><dl> 
<dt><b>--save \&quot;&lt;output path&gt;\&quot;</b></dt> 
<dd>save the current map to the given output path.</dd>
</dl><dl> 
<dt><b>--game &lt;quake | quake2 | hexen2 | halflife&gt;</b></dt> 
<dd>set the current game; used for certain conversions or operations.</dd>
</dl><h2>LUA LAYOUT</h2> 
<pre>entities = table[]
 [E].dict = array
     [D] = [ key, value ]
 [E].brushes = table[]
  [S].texture = string
  [S].plane_points = [ [ x, y, z ] [ x, y, z ] [ x, y, z ] ]
  [S].raw = table (can only contain ONE member:)
      .quaked = table
       .shift = [ x, y ]
       .rotate = number
       .scale = [ x, y ]
      .valve = table
       .axis = [ [ x, y, z ] [ x, y, z ] ]
       .shift = [ x, y ]
       .rotate = number
       .scale = [ x, y ]
      .bp = table
       .axis = [ [ x, y, z ] [ x, y, z ] ]
      .etp = table
       .shift = [ x, y ]
       .rotate = number
       .scale = [ x, y ]
       .tx2 = boolean
  [S].info = table or nil
      .contents = number
      .value = number
      .flags = number
  [S].plane = [ x, y, z, d ] (read-only)
  [S].vecs = [ [ x, y, z, d ] [ x, y, z, d ] ] (read-only)
</pre>
