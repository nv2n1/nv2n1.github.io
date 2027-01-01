---
title: "Catmandu::Fix::replace_all(3)"
name: "catmandu-fix-replace_all"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-replace_all/"
description: "Catmandu::Fix::replace_all – search and replace using regex expressions"
---

<p>Catmandu::Fix::replace_all – search and replace using regex expressions</p> <h2>SYNOPSIS</h2>
<pre><code>   # Extract a substring out of the value of a field
   # {author =&gt; "tom jones"}
   replace_all(author, '([^ ]+) ([^ ]+)', '$2, $1')
   # {author =&gt; "jones, tom"}</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
