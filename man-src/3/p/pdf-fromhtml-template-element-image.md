---
title: "PDF::FromHTML::Template::Element::Image(3)"
name: "pdf-fromhtml-template-element-image"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fromhtml-template-element-image/"
description: "PDF::FromHTML::Template::Element::Image – To embed images"
---

<p>PDF::FromHTML::Template::Element::Image – To embed images</p> <h2>NODE NAME</h2>
<p>IMAGE</p> <h2>INHERITANCE</h2>
<p>PDF::FromHTML::Template::Element</p> <h2>ATTRIBUTES</h2>
<ul> <li>FILENAME This is the filename for the image.</li> <li>TYPE If the image type is not specified in the filename, specify it here.</li> <li>SCALE / W / H This is used to scale the image. SCALE is a value by which the image's height and width will be multiplied to arrive at the final height and width. Or, you can set W and or H, as the width (or height) you want the image to have, once scaled. <p>The algorithm used to calculate scaling has changed, somewhat, from v0.05. It should result in better calculations, as it tries more avenues. Ultimately, if it cannot figure out what to do, it will set a SCALE of 0.5 and go from there.</p> </li> <li>BORDER This is a boolean, used to specify if you want to draw a border around the image</li> <li>COLOR Ignored unless BORDER is specified. This is the color of the border.</li>
</ul> <h2>CHILDREN</h2>
<p>None</p> <h2>AFFECTS</h2>
<p>Nothing</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;image filename=&quot;$Image1&quot;/&gt;
  &lt;image&gt;&lt;var name=&quot;Image1&quot;/&gt;&lt;/image&gt;
</pre>
<p>In both cases, the image specified by the parameter &quot;Image1&quot; will be placed at the current X/Y position.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p>
