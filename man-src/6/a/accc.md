---
title: "accc(6)"
name: "accc"
section: "6"
letter: "a"
url: "/docs/linux/man/6-accc/"
description: "accc – Ac3d Compiler"
---

<p>accc – Ac3d Compiler</p> <h2>SYNTAX</h2>
<p>accc [option] &lt;inputfile&gt; &lt;outputfile&gt; [dist][-order orderstring]</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>This manual describes the Ac3d compiler application that is shipped with the game TORCS.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-strip</b></dt> 
<dd>stripify any ac3d output models</dd> 
<dt><b>+o</b></dt> 
<dd>ac3d to ac3d: the result file is optimized in using groups by zone of track track must be named TKMNxxx dist is used to determine the distance of the objects</dd> 
<dt><b>+om</b></dt> 
<dd>ac3d to ac3d: the result is a vertex merged unique obj for smooth car only</dd> 
<dt><b>-o</b></dt> 
<dd>ac3d to obj <b>+s</b> ac3d to ac3d with strips (used for cars)</dd> 
<dt><b>+es &lt;angle_of_smooth&gt;</b></dt> 
<dd>ac3d to ac3d with strips (used for cars) and extended ac3d file output (computed normals) angle is in degrees: example: <i>+es 80.0 clkdtm_o.ac clkdtm.ac</i> the output file will also contains the secondary textcoord for the env sliding</dd> 
<dt><b>+et</b></dt> 
<dd>ac3d to ac3d with triangles (used for cars) and extended ac3d file output (normals normals)</dd> 
<dt><b>+etn</b></dt> 
<dd>ac3d to ac3d with triangles no split and extended ac3d file output (normals normals)</dd> 
<dt><b>+shad</b></dt> 
<dd>ac3d to ac3d with triangles, create a new ac3d file used for track shading, vertical mapping of a single texture</dd> 
<dt><b>&lt;inputfile&gt;</b></dt> 
 
<dt><b>&lt;outputfile&gt;</b></dt> 
 
<dt><b>-order <i>orderstring</i></b></dt> 
<dd>only used with <b>+es</b> , <b>+s</b> and <b>+et</b> <i>orderstring</i> is the order of the objects during the save for example: <i>HB;OB;OBM</i> is the names of the objet separate by a semicolon for imported NFS cars the object name <i>HB</i> must be used instead of: <i>HB</i></dd> 
<dt><b>-g &lt;outputfile&gt;</b></dt> 
<dd>for grouping multilayer ac3d track</dd> 
<dt><b>-l0 &lt;input filename&gt;</b></dt> 
<dd>the base geometry</dd> 
<dt><b>-l1 &lt;input filename&gt;</b></dt> 
<dd>the base geometry map-tiled</dd> 
<dt><b>-l2 &lt;input filename&gt;</b></dt> 
<dd>the base geometry skids/and grass details</dd> 
<dt><b>-l3 &lt;input filename&gt;</b></dt> 
<dd>the base geometry shadows</dd> 
<dt><b>-d3 &lt;val&gt;</b></dt> 
<dd>the max distance of groups in tkmn</dd> 
<dt><b>-d2 &lt;val&gt;</b></dt> 
<dd>the distance of group 2 in tkmn</dd> 
<dt><b>-d1 &lt;val&gt;</b></dt> 
<dd>the distance of group 1 in tkmn</dd> 
<dt><b>-S &lt;val&gt;</b></dt> 
<dd>the distance of splitting for TERRAIN* objects</dd> 
<dt><b>-es</b></dt> 
<dd>for extended ac3d file format for strips</dd> 
<dt><b>-nts</b></dt> 
<dd>no texture split (for debug)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>torcs</b>(6)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Rudy Godoy &lt;rudy@kernel-panik.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
