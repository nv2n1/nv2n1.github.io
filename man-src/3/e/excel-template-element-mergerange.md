---
title: "Excel::Template::Element::MergeRange(3)"
name: "excel-template-element-mergerange"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-mergerange/"
description: "Excel::Template::Element::MergeRange – Excel::Template::Element::MergeRange"
---

<p>Excel::Template::Element::MergeRange – Excel::Template::Element::MergeRange</p> <h2>PURPOSE</h2>
<p>To merge a range of cells in a spreadsheet</p> <h2>NODE NAME</h2>
<p>MERGE_RANGE</p> <h2>INHERITANCE</h2>
<p>ELEMENT</p> <h2>EFFECTS</h2>
<p>This will merge a range of cells.</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;cell ref=&quot;foo&quot;/&gt;
  &lt;cell ref=&quot;foo&quot;/&gt;
  &lt;cell ref=&quot;foo&quot;/&gt;
  &lt;merge_range ref=&quot;foo&quot;&gt;Text to insert into merged range&lt;/merge_range&gt;
</pre>
<p>Or a cross rows:</p>

<pre>  &lt;row&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
  &lt;/row&gt;
  &lt;row&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
    &lt;cell ref=&quot;foo&quot;/&gt;
    &lt;format&gt;
      &lt;merge_range ref=&quot;foo&quot;&gt;Text to insert into merged range&lt;/merge_range&gt;
    &lt;/format&gt;
  &lt;/row&gt;
</pre> <h2>AUTHOR</h2>
<p>Stevan Little (stevan.little@iinteractive.com)</p> <h2>SEE ALSO</h2>
<p>Nothing</p>
