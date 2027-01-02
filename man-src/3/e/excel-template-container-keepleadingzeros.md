---
title: "Excel::Template::Container::KeepLeadingZeros(3)"
name: "excel-template-container-keepleadingzeros"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-keepleadingzeros/"
description: "Excel::Template::Container::KeepLeadingZeros – Excel::Template::Container::KeepLeadingZeros"
---

<p>Excel::Template::Container::KeepLeadingZeros – Excel::Template::Container::KeepLeadingZeros</p> <h2>PURPOSE</h2>
<p>To set the keep_leading_zeros flag for the surrounding worksheet or any worksheets that might be contained within this node.</p> <h2>NODE NAME</h2>
<p>KEEP_LEADING_ZEROS</p> <h2>INHERITANCE</h2>
<p>CONTAINER</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>Alters how leading zeros are interpreted by Spreadsheet::WriteExcel.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;worksheet&gt;
    ... Cells here will NOT have leading-zeros preserved
    &lt;keep_leading_zeros&gt;
      ... Cells here will have leading-zeros preserved
    &lt;/keep_leading_zeros&gt;
    ... Cells here will NOT have leading-zeros preserved
  &lt;/worksheet&gt;
  &lt;keep_leading_zeros&gt;
    &lt;worksheet&gt;
      ... Cells here will have leading-zeros preserved
    &lt;/worksheet&gt;
    &lt;worksheet&gt;
      ... Cells here will have leading-zeros preserved
    &lt;/worksheet&gt;
  &lt;/keep_leading_zeros&gt;
</pre> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>CELL, Spreadsheet::WriteExcel</p>
