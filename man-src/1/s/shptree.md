---
title: "shptree(1)"
name: "shptree"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shptree/"
description: "shptree – create a quadtree-based spatial index for a Shape data set"
---

<p>shptree – create a quadtree-based spatial index for a Shape data set</p> <h2>SYNOPSIS</h2>
<pre><code>shptree
[ shpfile [depth] [index_format] | -v]</code></pre><h2>DESCRIPTION</h2>
<p><b>shptree</b> creates a quadtree-based spatial index for a Shape data set. The default tree depth is calculated so that each tree node (quadtree cell) contains 8 shapes. Do not use the default with point files, a value between 6 and 10 seems to work ok. Your millage may vary and you'll need to do some experimenting.</p>
<p>This utility is a must for any MapServer application that uses Shape data sets. <b>shptree</b> creates a spatial index of your Shape data set, using a quadtree method. This means that MapServer will use this index to quickly find the appropriate shapes to draw. It creates a file of the same name as your Shape data set, with a .qix file extension. The quadtree method breaks the file into 4 quadrants, recursively until only a few shapes are contained in each quadrant. This minimum number can be set with the <i>depth</i> parameter of the command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>shpfile</i></dt> 
<dd>The name of the .shp file to index.</dd> 
<dt><i>depth</i></dt> 
<dd>(Optional) The maximum depth of the index to create, default is 0 meaning that <b>shptree</b> will calculate a reasonable default depth.</dd> 
<dt><i>index_format</i></dt> 
<dd>(Optional) One of:</dd>
</dl> <dl> 
<dt><b>NL</b></dt> 
<dd>LSB byte order, using new index format</dd> 
<dt><b>NM</b></dt> 
<dd>MSB byte order, using new index format</dd>
</dl> <p>The following old format options are deprecated:</p> <dl> 
<dt><b>N</b></dt> 
<dd>Native byte order</dd> 
<dt><b>L</b></dt> 
<dd>LSB (intel) byte order</dd> 
<dt><b>M</b></dt> 
<dd>MSB byte order</dd>
</dl> <p>The default <i>index_format</i> on this system is: <b>NL</b></p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Display mapserver version and build options.</dd>
</dl> <h2>NOTES</h2>
<p>Shape data sets are native to MapServer, and therefore do not require the .shp extension in the DATA path of the LAYER. In fact, in order for MapServer to use the .qix extension you MUST NOT specify the extension, for example:</p>

<pre>       LAYER
         ...
         DATA &quot;us_states&quot;    #MapServer will search for us_states.qix and will use it
         ...
       END
       
       LAYER
         ...
         DATA &quot;us_states.shp&quot; #MapServer will search for us_states.shp.qix and won't find it
         ...
       END
      </pre>
<p>Note: As of MapServer 5.2 the qix will be used even when the .shp extension is specified.</p> <h2>EXAMPLE</h2>
<pre>shptree us_states.shp
  creating index of new  LSB format
      </pre>
<p>Result:</p>
<p>A file named 'us_states.qix' is created in the same location. (note that you can use the <b>shptreevis</b>(1) utility to view the actual quadtree quadrants that are used by MapServer in this qix file)</p> <h2>SEE ALSO</h2>
<p><b>shptreetst</b>(1), <b>shptreevis</b>(1), <b>sortshp</b>(1)</p>
<p>The <br/> shptree wiki page ⟨https://github.com/mapserver/mapserver/wiki/ShpTree⟩ may also contain information on this utility.</p>
