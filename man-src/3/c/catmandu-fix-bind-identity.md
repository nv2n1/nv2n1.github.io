---
title: "Catmandu::Fix::Bind::identity(3)"
name: "catmandu-fix-bind-identity"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-identity/"
description: "Catmandu::Fix::Bind::identity – a binder that doesn't influence computation"
---

<p>Catmandu::Fix::Bind::identity – a binder that doesn't influence computation</p> <h2>SYNOPSIS</h2>
<pre><code>        do identity()
           fix1()
           fix2()
           fix3()
           .
           .
           .
           fixN()
        end
        # will have the same (side)effects as
        fix1()
        fix2()
        fix3()
        .
        .
        .
        fixN()</code></pre><h2>DESCRIPTION</h2>
<p>The identity binder doesn't embody any computational strategy. It simply applies the bound fix functions to its input without any modification.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
