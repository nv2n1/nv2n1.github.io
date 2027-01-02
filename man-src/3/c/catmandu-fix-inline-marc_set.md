---
title: "Catmandu::Fix::Inline::marc_set(3)"
name: "catmandu-fix-inline-marc_set"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-inline-marc_set/"
description: "Catmandu::Fix::Inline::marc_set – A marc_set-er for Perl scripts (DEPRECATED)"
---

<p>Catmandu::Fix::Inline::marc_set – A marc_set-er for Perl scripts (DEPRECATED)</p> <h2>SYNOPSIS</h2>
<pre><code> use Catmandu::Fix::Inline::marc_set qw(:all);
 # Set to literal value
 my $data  = marc_set($data,'245[1]a', 'value');
 # Set to a copy of a deeply nested JSON path
 my $data  = marc_set($data,'245[1]a', '$.my.deep.field');
 =head1 DEPRECATED
 This module is deprecated. Use the inline functionality of L&lt;Catmandu::Fix::marc_set&gt; instead.
 =head1 SEE ALSO
 L&lt;Catmandu::Fix::marc_set&gt;</code></pre>
