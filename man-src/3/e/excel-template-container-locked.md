---
title: "Excel::Template::Container::Locked(3)"
name: "excel-template-container-locked"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-locked/"
description: "Excel::Template::Container::Locked – Excel::Template::Container::Locked"
---

<p>Excel::Template::Container::Locked – Excel::Template::Container::Locked</p> <h2>PURPOSE</h2>
<p>To format all children in locked</p> <h2>NODE NAME</h2>
<p>LOCKED</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container::Format</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>You must have protected the worksheet containing any cells that are affected by this format. Otherwise, this node will have no effect.</p> <h2>USAGE</h2>
<pre>  &lt;locked&gt;
    ... Children here
  &lt;/locked&gt;
</pre>
<p>In the above example, the children will be displayed (if they are displaying elements) in a locked format. All other formatting will remain the same and the &quot;locked&quot;-ness will end at the end tag.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>WORKSHEET, FORMAT</p>
