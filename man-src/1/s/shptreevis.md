---
title: "shptreevis(1)"
name: "shptreevis"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shptreevis/"
description: "shptreevis – view the quadtree quadrants of a .qix file"
---

<p>shptreevis – view the quadtree quadrants of a .qix file</p> <h2>SYNOPSIS</h2>
<pre><code>shptreevis
shapefile new_shapefile</code></pre><h2>DESCRIPTION</h2>
<p><b>shptreevis</b> can be used to view the quadtree quadrants that are part of a .qix file (that was created with the shptree utility).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>shapefile</i></dt> 
<dd>The name of the .shp file index.</dd> 
<dt><i>new_shapefile</i></dt> 
<dd>The name of the .shp file to create.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>shptreevis us_states.shp quad.shp
This new LSB index supports a shapefile with 2895 shapes, 10 depth
      </pre>
<p>Result:</p>
<p>A Shape data set named 'quad.shp' is created. You can now view this Shape data set in a desktop GIS (such as QGIS for example) to see the quadtrees that were created with the shptree command.</p>
<p><b>shptreevis result displayed in QGIS</b> <br/> ⟨http://mapserver.org/_images/shptreevis-example.png⟩</p> <h2>SEE ALSO</h2>
<p><b>shptree</b>(1), <b>shptreetst</b>(1), <b>sortshp</b>(1)</p>
