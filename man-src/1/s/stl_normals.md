---
title: "stl_normals(1)"
name: "stl_normals"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_normals/"
description: "stl_normals – stl_normals inspects and modifies normal data of an STL file."
---

<p>stl_normals – stl_normals inspects and modifies normal data of an STL file.</p> <h2>DESCRIPTION</h2>
<p>stl_normals inspects and modifies normal data of an STL file.</p>
<p>usage: stl_normals [ <b>-c</b> ] [ <b>-r</b> ] [ <b>-v</b> ] &lt;in file&gt; [ &lt;out file&gt; ]</p>
<dl> 
 
<dd>Checks the stored normals against calculated normals based on ordering of vertices.</dd>
</dl>
<p><b>-c</b> - if present will ignore the present normal values and calculate them based on the vertex ordering.</p>
<p><b>-r</b> - if present will reverse the winding order of the vertices.</p>
<p><b>-w</b> - if present will correct the winding order of the vertices based on the direction of the stored normal.</p>
<p><b>-v</b> - be verboze when printing out differing normals</p>
