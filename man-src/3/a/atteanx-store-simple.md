---
title: "AtteanX::Store::Simple(3)"
name: "atteanx-store-simple"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-store-simple/"
description: "AtteanX::Store::Simple – Simple, unindexed, in-memory RDF store"
---

<p>AtteanX::Store::Simple – Simple, unindexed, in-memory RDF store</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Store::Simple version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Store::Simple;</code></pre><h2>DESCRIPTION</h2>
<p>AtteanX::Store::Simple provides an in-memory quad-store.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the Attean::API::QuadStore class.</p>
<dl> 
<dt>&quot;new ( quads =&gt; \@quads )&quot;</dt> 
<dd>Returns a new memory-backed storage object.</dd> 
<dt>&quot;get_quads ( $subject, $predicate, $object, $graph )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf2/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
