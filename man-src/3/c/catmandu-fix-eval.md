---
title: "Catmandu::Fix::eval(3)"
name: "catmandu-fix-eval"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-eval/"
description: "Catmandu::Fix::eval – eval and execute fixes defined in a field"
---

<p>Catmandu::Fix::eval – eval and execute fixes defined in a field</p> <h2>SYNOPSIS</h2>
<pre><code>    # {fixes =&gt; 'add_field(foo,bar)'}
    eval(fixes)
    # {fixes =&gt; 'add_field(foo,bar)', foo =&gt; 'bar'}
    # {fixes =&gt; ['add_field(foo,bar)','upcase(foo)'], foo =&gt; 'bar'}
    eval(fixes)
    # {fixes =&gt; ['add_field(foo,bar)','upcase(foo)'], foo =&gt; 'BAR'}</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
