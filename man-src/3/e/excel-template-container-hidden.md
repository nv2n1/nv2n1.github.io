---
title: "Excel::Template::Container::Hidden(3)"
name: "excel-template-container-hidden"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-hidden/"
description: "Excel::Template::Container::Hidden – Excel::Template::Container::Hidden"
---

<p>Excel::Template::Container::Hidden – Excel::Template::Container::Hidden</p> <h2>PURPOSE</h2>
<p>To format all children in hidden</p> <h2>NODE NAME</h2>
<p>HIDDEN</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container::Format</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>You must have protected the worksheet containing any cells that are affected by this format. Otherwise, this node will have no effect.</p> <h2>USAGE</h2>
<pre>  &lt;hidden&gt;
    ... Children here
  &lt;/hidden&gt;
</pre>
<p>In the above example, the children will be displayed (if they are displaying elements) in a hidden format. All other formatting will remain the same and the &quot;hidden&quot;-ness will end at the end tag.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>WORKSHEET, FORMAT</p>
