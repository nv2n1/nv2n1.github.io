---
title: "GO::Handlers::base(3)"
name: "go-handlers-base"
section: "3"
letter: "g"
url: "/docs/linux/man/3-go-handlers-base/"
description: "GO::Handlers::base – Default Handler, other handlers inherit from this class"
---

<pre>  GO::Handlers::base     - default handler
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use GO::Handlers::base</code></pre><h2>DESCRIPTION</h2>
<p>Default Handler, other handlers inherit from this class</p>
<p>this class catches events (start, end and body) and allows the subclassing module to intercept these. unintercepted events get pushed into a tree</p>
<p>See GO::Parser for details on parser/handler architecture</p> <h2>PUBLIC METHODS -</h2> <h3>strictorder</h3>
<pre>  Usage   - $handler-&gt;strictorder(1);
  Returns -
  Args    -
</pre>
<p>boolean accessor; if set, then terms passed must be in order</p>
