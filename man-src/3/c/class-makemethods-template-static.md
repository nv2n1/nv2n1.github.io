---
title: "Class::MakeMethods::Template::Static(3)"
name: "class-makemethods-template-static"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-static/"
description: "Class::MakeMethods::Template::Static – Deprecated name for Global"
---

<p>Class::MakeMethods::Template::Static – Deprecated name for Global</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Global (
    scalar          =&gt; [ 'foo' ]
  );
  
  package main;
  MyObject-&gt;foo('bar')
  print MyObject-&gt;foo();
  ...
  print $my_instance-&gt;foo(); # same thing</code></pre><h2>DESCRIPTION</h2>
<p>Earlier versions of this package included a package named Class::MakeMethods::Template::Static.</p>
<p>However, in hindsight, this name was poorly chosen, as it suggests a constant, unchanging value, whereas the actual functionality is akin to traditional &quot;global&quot; variables.</p>
<p>This functionality is now provided by Class::MakeMethods::Template::Global, of which this is an empty subclass retained to provide backwards compatibility.</p> <h2>SEE ALSO</h2>
<p>Class::MakeMethods::Template::Global.</p>
