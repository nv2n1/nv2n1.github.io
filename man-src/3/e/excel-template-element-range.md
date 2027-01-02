---
title: "Excel::Template::Element::Range(3)"
name: "excel-template-element-range"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-range/"
description: "Excel::Template::Element::Range – Excel::Template::Element::Range"
---

<p>Excel::Template::Element::Range – Excel::Template::Element::Range</p> <h2>PURPOSE</h2>
<p>Returns a range of cell locations (i.e. B2:C2) that contains all calls using this reference. To return the location of the last cell, use BACKREF.</p> <h2>NODE NAME</h2>
<p>RANGE</p> <h2>INHERITANCE</h2>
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
    &lt;formula&gt;=SUM(&lt;range ref=&quot;that_cell&quot;&gt;)&lt;/formula&gt;
  &lt;/row&gt;
</pre>
<p>The formula in row 2 would be =SUM(B1:C1).</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rkinyon@columbus.rr.com)</p> <h2>SEE ALSO</h2>
<p>CELL, BACKREF</p>
