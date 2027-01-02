---
title: "Excel::Template::Container::Scope(3)"
name: "excel-template-container-scope"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-scope/"
description: "Excel::Template::Container::Scope – Excel::Template::Container::Scope"
---

<p>Excel::Template::Container::Scope – Excel::Template::Container::Scope</p> <h2>PURPOSE</h2>
<p>To provide scoping of parameters for children</p> <h2>NODE NAME</h2>
<p>SCOPE</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container</p> <h2>ATTRIBUTES</h2>
<p>None</p> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;scope param1=&quot;value1&quot; param2=&quot;value2&quot;&gt;
    ... Children here ...
  &lt;/scope&gt;
</pre>
<p>In the above example, the children would all have access to the parameters param1 and param2. This is useful if you have a section of your template that all has the same set of parameter values, but don't have a common parent.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p>
