---
title: "Catmandu::Fix::Condition::is_false(3)"
name: "catmandu-fix-condition-is_false"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-is_false/"
description: "Catmandu::Fix::Condition::is_false – only execute fixes if all path values are the boolean false, 0 or \"false\""
---

<p>Catmandu::Fix::Condition::is_false – only execute fixes if all path values are the boolean false, 0 or &quot;false&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    if is_false(data.*.has_error)
        ...
    end
    # strict only matches a real bool, not 0 or "0" or "false"
    if is_false(data.*.has_error, strict: 1)
        ...
    end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
