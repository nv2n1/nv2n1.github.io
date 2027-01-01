---
title: "Catmandu::Fix::Bind::Group(3)"
name: "catmandu-fix-bind-group"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-group/"
description: "Catmandu::Fix::Bind::Group – a role for a binder that executes all fixes as one group"
---

<p>Catmandu::Fix::Bind::Group – a role for a binder that executes all fixes as one group</p> <h2>SYNOPSIS</h2>
<pre><code>    # Fixes fix1(), ... fixN() will be passed as one function to the internal 'bind' method
        do identity()
           fix1()
           .
           .
           fixN()
        end
    # Fixes fix1(), ... fixN() will be passed as one by one to the internal 'bind' method
    do maybe()
       fix1()
       .
       .
       fixN()
    end</code></pre><h2>DESCRIPTION</h2>
<p>This role flags a Catmandu::Fix::Bind implementation as a Catmandu::Fix::Bind::Group. All fixes inside a Bind will be treated as one singular function.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
