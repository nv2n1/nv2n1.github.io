---
title: "qmt_map2jnx(1)"
name: "qmt_map2jnx"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmt_map2jnx/"
description: "qmt_map2jnx – convert map to JNX"
---

<p>qmt_map2jnx – convert map to JNX</p>
 <h2>SYNOPSIS</h2>
<pre><code>qmt_map2jnx -q &lt;1..100&gt; -s &lt;411|422|444&gt; -p &lt;0..&gt; -c "copyright notice" -m "BirdsEye" -n "Unknown" -x file1_scale,file2_scale,...,fileN_scale &lt;file1&gt; &lt;file2&gt; ... &lt;fileN&gt; &lt;outputfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>qmt_map2jnx</b> is a helper utility for <a href="/docs/linux/man/1-qmapshack/">qmapshack</a>(1) to convert a map to JNX format.</p>
<p>The projection of the input files must have the same latitude along a pixel row. Mecator and Longitude/Latitude projections match this this property. Transversal Merkator or Lambert projections do not.</p>
<p>To rectify a geotiff map, you can use the gdalwarp command, e.g.</p>
<dl> 
 
<dd>gdalwarp -t_srs &quot;EPSG:4326&quot; &lt;inputfile&gt; &lt;outputfile&gt;</dd>
</dl>
<p>Scale levels must be pass in same order as level files pointed. Empty and zero values equal to autodetect. We can point only needed levels, like:</p>
<dl> 
 
<dd>-x 45356,,,75; -x ,,,,75</dd>
</dl>
<p>Calculated levels table can be found:</p>
<dl> 
<dt>•</dt> 
<dd>English: http://whiter.brinkster.net/en/JNX.shtml</dd> 
<dt>•</dt> 
<dd>Russian: http://whiter.brinkster.net/JNX.shtml</dd>
</dl>
<p>Most common values for different map scales:</p>
<dl> 
 
<dd>JNX scale Map scale <br/> ------------- --------- <br/> 78125-31250 1:1 000 000 <br/> 20834-7813 1:500 000 <br/> 7813-3125 1:200 000 <br/> 3125-2084 1:100 000 <br/> 2084-782 1:50 000 <br/> 782-32 1:25 000 <br/> 32-21 1:10 000 <br/> 21-14 1:5000, 1:2000  </dd>
</dl> <h2>OPTIONS</h2>
<p><b>-q</b> <br/> The JPEG quality from 1 to 100. Default is 75</p>
<p><b>-s</b> <br/> The chroma subsampling. Default is 411 <br/> <br/> <b>-p</b> <br/> The product ID. Default is 0 <br/> <br/> <b>-c</b> <br/> The copyright notice. Default is &quot;Unknown&quot; <br/> <br/> <b>-m</b> <br/> The subscription product name. Default is &quot;BirdsEye&quot;</p>
<p><b>-n</b> <br/> The map name. Default is &quot;Unknown&quot;</p>
<p><b>-z</b> <br/> The z order (drawing order). Default is 25</p>
<p><b>-x</b> <br/> Override levels scale. Default: autodetect</p>
 <h2>SEE ALSO</h2>
<p>https://github.com/Maproom/qmapshack/wiki/DocMain</p>
 <h2>AUTHOR</h2>
<p>qmt_map2jnx was written and is currently maintained by Oliver Eichler <b>&lt;oliver.eichler@gmx.de&gt;</b>.</p>
