---
title: "Excel::Template::Element::Var(3)"
name: "excel-template-element-var"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-element-var/"
description: "Excel::Template::Element::Var – Excel::Template::Element::Var"
---

<p>Excel::Template::Element::Var – Excel::Template::Element::Var</p> <h2>PURPOSE</h2>
<p>To provide parameter substitution.</p> <h2>NODE NAME</h2>
<p>VAR</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Element</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>NAME <p>This is the name of the parameter to substitute here.</p> </dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>This will only be used within CELL tags.</p> <h2>USAGE</h2>
<p>This is used exactly like HTML::Template's TMPL_VAR. There is one exception - since you can have variable names inside the parameters, you can do something like:</p>

<pre>  &lt;loop name=&quot;LOOPY&quot;&gt;
    &lt;var name=&quot;$SomeParam&quot;/&gt;
  &lt;/loop&gt;
</pre>
<p>Where the actual name to be substituted is, itself, a parameter.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p> <h2>SEE ALSO</h2>
<p>CELL</p>
