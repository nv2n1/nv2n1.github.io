---
title: "Catmandu::Fix::Inline::marc_add(3)"
name: "catmandu-fix-inline-marc_add"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-inline-marc_add/"
description: "Catmandu::Fix::Inline::marc_add- A marc_add-er for Perl scripts (DEPRECATED)"
---

<p>Catmandu::Fix::Inline::marc_add- A marc_add-er for Perl scripts (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code> use Catmandu::Fix::Inline::marc_add qw(:all);
 # Set to a literal value
 my $data  = marc_add($data, '245',  a =&gt; 'value');
 # Set to a copy of a deeply nested JSON path
 my $data  = marc_add($data, '245',  a =&gt; '$.my.deep.field');</code></pre><h2>DEPRECATED</h2>
<p>This module is deprecated. Use the inline functionality of Catmandu::Fix::marc_add instead.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::marc_add</p>
