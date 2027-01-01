---
title: "Catmandu::Fix::Condition::exists(3)"
name: "catmandu-fix-condition-exists"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-exists/"
description: "Catmandu::Fix::Condition::exists – only execute fixes if the path exists"
---

<p>Catmandu::Fix::Condition::exists – only execute fixes if the path exists</p> <h2>SYNOPSIS</h2>
<pre><code>   # uppercase the value of field 'foo' if the field 'oogly' exists
   if exists(oogly)
     upcase(foo) # foo =&gt; 'BAR'
   end
   # inverted
   unless exists(oogly)
     upcase(foo) # foo =&gt; 'bar'
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
