---
title: "Catmandu::Fix::int(3)"
name: "catmandu-fix-int"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-int/"
description: "Catmandu::Fix::int – convert a value to an integer"
---

<p>Catmandu::Fix::int – convert a value to an integer</p> <h2>SYNOPSIS</h2>
<pre><code>    # year =&gt; "2016"
    int(year)
    # year =&gt; 2016
    # foo =&gt; "bar-123baz"
    int(foo)
    # foo =&gt; -123
    # foo =&gt; ""
    int(foo)
    # foo =&gt; 0
    # foo =&gt; "abc"
    int(foo)
    # foo =&gt; 0
    # foo =&gt; []
    int(foo)
    # foo =&gt; 0
    # foo =&gt; ["a", "b", "c"]
    int(foo)
    # foo =&gt; 3
    # foo =&gt; {a =&gt; "b", c =&gt; "d"}
    int(foo)
    # foo =&gt; 2</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
