---
title: "sortshp(1)"
name: "sortshp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sortshp/"
description: "sortshp – sort a Shape data set"
---

<p>sortshp – sort a Shape data set</p> <h2>SYNOPSIS</h2>
<pre><code>sortshp
[ infile outfile item [ascending | descending] | -v]</code></pre><h2>DESCRIPTION</h2>
<p><b>sortshp</b> sorts a Shape data set based on a single column in ascending or descending order. Supports INTEGER, DOUBLE and STRING column types. Useful for prioritizing shapes for rendering and/or labeling.</p>
<p>The idea here is that if you know that you need to display a certain attribute classed by a certain value, it will be faster for MapServer to access that value if it is at the beginning of the attribute file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>infile</i></dt> 
<dd>The name of the .shp file</dd> 
<dt><i>outfile</i></dt> 
<dd>The name of the .shp/.shx and .dbf files to create</dd> 
<dt><i>item</i></dt> 
<dd>Name of the field to sort on</dd> 
<dt><i>ascending</i>, <i>descending</i></dt> 
<dd>Sort order (default: ascending)</dd> 
<dt><b>-v</b></dt> 
<dd>Display mapserver version and build options.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This example uses a roads file ('roads_ugl') that has a field with road classes in integer format ('class1').</p>

<pre>       sortshp roads_ugl roads-sort class1 ascending
      </pre>
<p>Result:</p>
<p>A new Shape data set named 'roads-sort.shp' is created with shapes sorted in ascending order, according to the values in the 'class1' field.</p>
<p><b>Figure 1: Attributes Before sortshp</b> <br/> ⟨http://mapserver.org/_images/sortshp-before.png⟩</p>
<p><b>Figure 2: Attributes After sortshp</b> <br/> ⟨http://mapserver.org/_images/sortshp-after.png⟩</p> <h2>SEE ALSO</h2>
<p><b>map2img</b>(1), <b>shptree</b>(1), <b>shptreetst</b>(1), <b>shptreevis</b>(1)</p>
