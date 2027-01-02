---
title: "AtteanX::Store::SimpleTripleStore(3)"
name: "atteanx-store-simpletriplestore"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-store-simpletriplestore/"
description: "AtteanX::Store::SimpleTripleStore – SimpleTripleStore, unindexed, in-memory RDF store"
---

<p>AtteanX::Store::SimpleTripleStore – SimpleTripleStore, unindexed, in-memory RDF store</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Store::SimpleTripleStore version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Store::SimpleTripleStore;</code></pre><h2>DESCRIPTION</h2>
<p>AtteanX::Store::SimpleTripleStore provides an in-memory triple-store.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the Attean::API::QuadStore class.</p>
<dl> 
<dt>&quot;new ( triples =&gt; \@triples )&quot;</dt> 
<dd>Returns a new memory-backed storage object.</dd> 
<dt>&quot;get_triples ( $subject, $predicate, $object )&quot;</dt> 
<dd>Returns a stream object of all statements matching the specified subject, predicate and objects. Any of the arguments may be undef to match any value.</dd> 
<dt>add_triple( $t )</dt> 
 
<dt>remove_triple( $t )</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf2/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
