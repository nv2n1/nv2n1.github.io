---
title: "Excel::Template::Element::Cell(3)"
name: "excel-template-element-cell"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-cell/"
description: "Excel::Template::Element::Cell – Excel::Template::Element::Cell"
---

<p>Excel::Template::Element::Cell – Excel::Template::Element::Cell</p> <h2>PURPOSE</h2>
<p>To actually write stuff to the worksheet</p> <h2>NODE NAME</h2>
<p>CELL</p> <h2>INHERITANCE</h2>
<p>ELEMENT</p> <h2>ATTRIBUTES</h2>
<ul> <li>TEXT <p>This is the text to write to the cell. This can either be text or a parameter with a dollar-sign in front of the parameter name.</p> </li> <li>COL <p>Optionally, you can specify which column you want this cell to be in. It can be either a number (zero-based) or an offset. See Excel::Template for more info on offset-based numbering.</p> </li> <li>REF <p>Adds the current cell to the a list of cells that can be backreferenced. This is useful when the current cell needs to be referenced by a formula. See BACKREF and RANGE.</p> </li> <li>WIDTH <p>Sets the width of the column the cell is in. The last setting for a given column will win out.</p> </li> <li>TYPE <p>This allows you to specify what write_*() method will be used. The default is to call <b>write()</b> and let Spreadsheet::WriteExcel make the right call. However, you may wish to override it. Excel::Template will not do any form of validation on what you provide. You are assumed to know what you're doing.</p> <p>The legal types (taken from Spreadsheet::WriteExcel) are:</p> </li> <li>COMMENT <p>Add a comment to the cell</p> </li>
</ul> <ul> <li>blank</li> <li>formula</li> <li>number</li> <li>string</li> <li>url</li> <li>date_time</li>
</ul> <p>other write_* methods as defined defined Spreadsheet::WriteExcel would be integrated by request</p> <h2>CHILDREN</h2>
<p>FORMULA</p> <h2>EFFECTS</h2>
<p>This will consume one column in the current row.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;cell text=&quot;Some Text Here&quot;/&gt;
  &lt;cell&gt;Some other text here&lt;/cell&gt;
  &lt;cell text=&quot;$Param2&quot;/&gt;
  &lt;cell&gt;Some &lt;var name=&quot;Param&quot;&gt; text here&lt;/cell&gt;
</pre>
<p>In the above example, four cells are written out. The first two have text hard-coded. The second two have variables. The third and fourth items have another thing that should be noted. If you have text where you want a variable in the middle, you have to use the latter form. Variables within parameters are the entire parameter's value.</p>
<p>Please see Spreadsheet::WriteExcel for what constitutes a legal formula.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>ROW, VAR, FORMULA</p>
