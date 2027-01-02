---
title: "Excel::Template::Container::Loop(3)"
name: "excel-template-container-loop"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template-container-loop/"
description: "Excel::Template::Container::Loop – Excel::Template::Container::Loop"
---

<p>Excel::Template::Container::Loop – Excel::Template::Container::Loop</p> <h2>PURPOSE</h2>
<p>To provide looping</p> <h2>NODE NAME</h2>
<p>LOOP</p> <h2>INHERITANCE</h2>
<p>Excel::Template::Container</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>•</dt> 
<dd>NAME <p>This is the name of the loop. It's used to identify within the parameter set what variables to expose to the children nodes each iteration.</p> </dd>
</dl> <h2>CHILDREN</h2>
<p>None</p> <h2>EFFECTS</h2>
<p>None</p> <h2>DEPENDENCIES</h2>
<p>None</p> <h2>USAGE</h2>
<pre>  &lt;loop name=&quot;LOOPY&quot;&gt;
    ... Children here ...
  &lt;/loop&gt;
</pre>
<p>In the above example, the children nodes would have access to the LOOPY array of hashes as parameters. Each iteration through the array would expose a different hash of parameters to the children.</p>
<p>These loops work just like HTML::Template's loops. (I promise I'll give more info here!)</p>
<p>There is one difference - I prefer using Perl-like scoping, so accessing of variables outside the LOOP scope from within is perfectly acceptable. You can also hide outside variables with inner values, if you desire, just like Perl.</p> <h2>AUTHOR</h2>
<p>Rob Kinyon (rob.kinyon@gmail.com)</p>
