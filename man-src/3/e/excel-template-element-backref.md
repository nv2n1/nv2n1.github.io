---
title: "Excel::Template::Element::Backref(3)"
name: "excel-template-element-backref"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-backref/"
description: "Excel::Template::Element::Backref – Excel::Template::Element::Backref"
---

<p>Excel::Template::Element::Backref – Excel::Template::Element::Backref</p> <h2>PURPOSE</h2>
<p>Returns the cell location (i.e. B2) of the last cell to name this reference. To return the location of the entire range of cells to name this reference see RANGE.</p> <h2>NODE NAME</h2>
<p>BACKREF</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Element</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>REF <p>This is the name of the reference to look up.</p> </dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>This will only be used within CELL tags.</p> <h2>USAGE</h2>
<p>In the example...</p>

<pre>  &lt;row&gt;
    &lt;cell ref=&quot;this_cell&quot;/&gt;&lt;cell ref=&quot;that_cell&quot;&gt;&lt;cell ref=&quot;that_cell&quot;&gt;
  &lt;/row&gt;
  &lt;row&gt;
    &lt;formula&gt;=&lt;backref ref=&quot;this_cell&quot;&gt;+&lt;backref ref=&quot;that_cell&quot;&gt;&lt;/formula&gt;
  &lt;/row&gt;
</pre>
<p>The formula in row 2 would be =A1+C1. C1 is the last to reference &quot;that_cell&quot;.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>CELL, RANGE</p>
