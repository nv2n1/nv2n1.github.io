---
title: "Catmandu::Fix::Condition::any_match(3)"
name: "catmandu-fix-condition-any_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-any_match/"
description: "Catmandu::Fix::Condition::any_match – only execute fixes if any path value matches the given regex"
---

<p>Catmandu::Fix::Condition::any_match – only execute fixes if any path value matches the given regex</p> <h2>SYNOPSIS</h2>
<pre><code>   # uppercase the value of field 'foo' if at least one member of 'oogly' has the value 'doogly'
   if any_match(oogly, "doogly")
     upcase(foo) # foo =&gt; 'BAR'
   end
   # case insensitive search for 'doogly' in 'oogly' fields
   if any_match(oogly.*, "(?i)doogly")
     ...
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
