---
title: "Catmandu::Fix::Bind::maybe(3)"
name: "catmandu-fix-bind-maybe"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-maybe/"
description: "Catmandu::Fix::Bind::maybe – a binder that skips fixes if one returns undef or dies"
---

<p>Catmandu::Fix::Bind::maybe – a binder that skips fixes if one returns undef or dies</p> <h2>SYNOPSIS</h2>
<pre><code> do maybe()
    foo()
    return_undef() # rest will be ignored
    bar()
 end</code></pre><h2>DESCRIPTION</h2>
<p>The maybe binder computes all the Fix function and ignores fixes that throw exceptions.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
