---
title: "Catmandu::Fix::Bind::with(3)"
name: "catmandu-fix-bind-with"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-with/"
description: "Catmandu::Fix::Bind::with – a binder that computes Fix-es in the context of a path"
---

<p>Catmandu::Fix::Bind::with – a binder that computes Fix-es in the context of a path</p> <h2>SYNOPSIS</h2>
<pre><code>     # Input data
     data:
     - name: patrick
     - name: nicolas
    # Fix
    do with(path:data)
        if all_match(name,nicolas)
            reject()
        end
    end
    # will produce
    data:
     - name: patrick</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;with&quot; bind allows to run fixes in the scope of a path.</p>
<p>Given a deep nested data structure :</p>

<pre>    my:
      deep:
        field:
           name: James Brown
</pre>
<p>these two fixes are equal:</p>

<pre>    add_field(my.deep.field.style, funk)
    do with(path:my.deep.field)
        add_field(style,funk)
    end
</pre> <h2>CONFIGURATION</h2> <h3>path</h3>
<p>The path to a list in the data.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p>
