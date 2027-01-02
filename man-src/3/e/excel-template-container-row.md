---
title: "Excel::Template::Container::Row(3)"
name: "excel-template-container-row"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-row/"
description: "Excel::Template::Container::Row – Excel::Template::Container::Row"
---

<p>Excel::Template::Container::Row – Excel::Template::Container::Row</p> <h2>PURPOSE</h2>
<p>To provide a row context for CELL tags</p> <h2>NODE NAME</h2>
<p>ROW</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>HEIGHT <p>Sets the height of the row. The last setting for a given row will win out.</p> </dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>Each ROW tag will consume one row of the workbook. When the ROW tag starts, it will set the COL value to 0.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;row&gt;
    ... Children here
  &lt;/row&gt;
</pre>
<p>Generally, you will have CELL and/or FORMULA tags within a ROW.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>CELL, FORMULA</p>
