---
title: "stl_transform(1)"
name: "stl_transform"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_transform/"
description: "stl_transform – stl_transform performs any number of transformations to an STL file."
---

<p>stl_transform – stl_transform performs any number of transformations to an STL file.</p> <h2>DESCRIPTION</h2>
<p>stl_transform performs any number of transformations to an STL file.</p>
<p>usage: stl_transform [[ &lt;transformation&gt; ] ...] &lt;input file&gt; &lt;output file&gt;</p>
<dl> 
 
<dd>Performs any number of the following transformations in the order they are listed on the command line:</dd>
</dl>
<p><b>-rx</b> &lt;angle&gt; - rotates &lt;angle&gt; degrees about the x-axis</p>
<p><b>-ry</b> &lt;angle&gt; - rotates &lt;angle&gt; degrees about the y-axis</p>
<p><b>-rz</b> &lt;angle&gt; - rotates &lt;angle&gt; degrees about the z-axis</p>
<p><b>-s</b> &lt;s&gt; - uniformly scales x, y and z by &lt;s&gt; (cannot be 0)</p>
<p><b>-sx</b> &lt;x&gt; - scales by &lt;x&gt; in x (cannot be 0)</p>
<p><b>-sy</b> &lt;y&gt; - scales by &lt;y&gt; in y (cannot be 0)</p>
<p><b>-sz</b> &lt;z&gt; - scales by &lt;z&gt; in z (cannot be 0)</p>
<p><b>-tx</b> &lt;x&gt; - translates &lt;x&gt; units in x</p>
<p><b>-ty</b> &lt;y&gt; - translates &lt;y&gt; units in y</p>
<p><b>-tz</b> &lt;z&gt; - translates &lt;z&gt; units in z</p>
