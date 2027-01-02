---
title: "Excel::Template::Element::Image(3)"
name: "excel-template-element-image"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-image/"
description: "Excel::Template::Element::Image – Excel::Template::Element::Image"
---

<p>Excel::Template::Element::Image – Excel::Template::Element::Image</p> <h2>PURPOSE</h2>
<p>To insert an image into the worksheet</p> <h2>NODE NAME</h2>
<p>IMAGE</p> <h2>INHERITANCE</h2>
<p>ELEMENT</p> <h2>EFFECTS</h2>
<p>This will consume one column in the current row.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;image path=&quot;/Some/Full/Path&quot; /&gt;
  &lt;image path=&quot;/Some/Full/Path&quot; offset=&quot;2,5&quot; /&gt;
  &lt;image path=&quot;/Some/Full/Path&quot; scale=&quot;2,0.4&quot; /&gt;
  &lt;image path=&quot;/Some/Full/Path&quot; offset=&quot;4,0&quot; scale=&quot;0,2&quot; /&gt;
</pre>
<p>Please see &quot;&quot; in Spreadsheet::WriteExcel for more information about the offset and scaling options as well as any other restrictions that might be in place. This node does <b>NOT</b> perform any sort of validation upon your parameters. You are assumed to know what you are doing.</p>
<p>Note that the offset and scaling values are &quot;X,Y&quot;. You <i>must</i> provide both values, even if the Y value is 0. If you provide a 0 value for either scaling option, &quot;&quot; in Spreadsheet::WriteExcel will default that to 1.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>Nothing</p>
