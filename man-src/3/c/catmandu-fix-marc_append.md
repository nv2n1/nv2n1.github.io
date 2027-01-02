---
title: "Catmandu::Fix::marc_append(3)"
name: "catmandu-fix-marc_append"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_append/"
description: "Catmandu::Fix::marc_append – add a value at the end of a MARC field"
---

<p>Catmandu::Fix::marc_append – add a value at the end of a MARC field</p> <h2>SYNOPSIS</h2>
<pre><code>    # Append a period at the end of the 100 field
    marc_append(100,".")</code></pre><h2>DESCRIPTION</h2>
<p>Append a value at the end of a MARC (sub)field</p> <h2>METHODS</h2> <h3>marc_append(MARC_PATH , VALUE)</h3>
<p>For each (sub)field matching the MARC_PATH append the VALUE to the last subfield. This value can be a literal or reference an existing field in the record using the dollar JSON_PATH syntax.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_append as =&gt; 'marc_append';
    my $data = { record =&gt; [...] };
    $data = marc_append($data, '100', '.');
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
