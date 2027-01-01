---
title: "Catmandu::Fix::move_field(3)"
name: "catmandu-fix-move_field"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-move_field/"
description: "Catmandu::Fix::move_field – move a field to another place in the data structure"
---

<p>Catmandu::Fix::move_field – move a field to another place in the data structure</p> <h2>SYNOPSIS</h2>
<pre><code>   # Move single fields
   # Move 'foo.bar' to 'bar.foo'
   move_field(foo.bar, bar.foo)
   # Move multipe fields
   # Data:
   # a:
   #   b: test1
   #   c: test2
   move_field(a,z)  # -&gt; Move all the 'a' to 'z'
                    # z:
                    #   b: test1
                    #   c: test2
   # Data:
   # a:
   #   b: test1
   #   c: test2
   move_field(a,.)  # -&gt; Move the fields 'b' and 'c' to the root
                    # b: test1
                    # c: test2</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
