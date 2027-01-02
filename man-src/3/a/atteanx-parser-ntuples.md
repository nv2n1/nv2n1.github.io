---
title: "AtteanX::Parser::NTuples(3)"
name: "atteanx-parser-ntuples"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-ntuples/"
description: "AtteanX::Parser::NTuples – Shared functionality for N-Triples and N-Quads parsers"
---

<p>AtteanX::Parser::NTuples – Shared functionality for N-Triples and N-Quads parsers</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::NTuples version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a base class for RDF formats N-Triples and N-Quads.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;blank_nodes&quot;</dt> 
 
<dt>&quot;has_blank_nodes_map&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>parse_term_from_bytes( $bytes )</dt> 
<dd>Parses the given $bytes and returns a corresponding Attean::API::Term object.</dd> 
<dt>parse_iter_from_bytes( $data )</dt> 
<dd>Returns an iterator of Attean::API::Binding objects that result from parsing the data read from the UTF-8 encoded byte string $data.</dd> 
<dt>parse_iter_from_io( $fh )</dt> 
<dd>Returns an iterator of Attean::API::Binding objects that result from parsing the data read from the IO::Handle object $fh.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
