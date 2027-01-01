---
title: "Catmandu::Fix::string(3)"
name: "catmandu-fix-string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-string/"
description: "Catmandu::Fix::string – convert a value to a string"
---

<p>Catmandu::Fix::string – convert a value to a string</p> <h2>SYNOPSIS</h2>
<pre><code>    # year =&gt; 2016
    string(year)
    # year =&gt; "2016"
    # foo =&gt; ["a", "b", "c"]
    string(foo)
    # foo =&gt; "abc"
    # foo =&gt; ["a", {b =&gt; "c"}, "d"]
    string(foo)
    # foo =&gt; ""
    
    # foo =&gt; {2 =&gt; "b", 1 =&gt; "a"}
    string(foo)
    # foo =&gt; "ab"
    # foo =&gt; {a =&gt; ["b"]}
    string(foo)
    # foo =&gt; ""</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
