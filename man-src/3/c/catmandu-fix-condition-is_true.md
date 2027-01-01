---
title: "Catmandu::Fix::Condition::is_true(3)"
name: "catmandu-fix-condition-is_true"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-is_true/"
description: "Catmandu::Fix::Condition::is_true – only execute fixes if all path values are the boolean true, 1 or \"true\""
---

<p>Catmandu::Fix::Condition::is_true – only execute fixes if all path values are the boolean true, 1 or &quot;true&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    if is_true(data.*.has_error)
        ...
    end
    # strict only matches a real bool, not 1 or "1" or "true"
    if is_true(data.*.has_error, strict: 1)
        ...
    end</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
