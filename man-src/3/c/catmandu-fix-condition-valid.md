---
title: "Catmandu::Fix::Condition::valid(3)"
name: "catmandu-fix-condition-valid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-valid/"
description: "Catmandu::Fix::Condition::valid – Execute fixes if the data passes validation"
---

<p>Catmandu::Fix::Condition::valid – Execute fixes if the data passes validation</p> <h2>SYNOPSIS</h2>
<pre><code>    # reject all items not conforming to a schema
    select valid('', JSONSchema, schema: "my/schema.json")
    # check the author field
    unless valid(author, JSONSchema, schema: "my/author.schema.json")
       ... # repair or give warning
    end</code></pre><h2>SEE ALSO</h2>
<p>See Catmandu::Fix::validate to check and get validation errors.</p>
