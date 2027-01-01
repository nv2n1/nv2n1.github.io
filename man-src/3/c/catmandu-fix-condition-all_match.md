---
title: "Catmandu::Fix::Condition::all_match(3)"
name: "catmandu-fix-condition-all_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-all_match/"
description: "Catmandu::Fix::Condition::all_match – only execute fixes if all path values match the given regex"
---

<p>Catmandu::Fix::Condition::all_match – only execute fixes if all path values match the given regex</p> <h2>SYNOPSIS</h2>
<pre><code>   # uppercase the value of field 'foo' if all members of 'oogly' have the value 'doogly'
   if all_match(oogly.*, "doogly")
     upcase(foo) # foo =&gt; 'BAR'
   end
   # case insensitive search for 'doogly' in all 'oogly'
   if all_match(oogly.*, "(?i)doogly")
     ...
   end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
