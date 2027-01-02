---
title: "AtteanX::Parser::Trig(3)"
name: "atteanx-parser-trig"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-trig/"
description: "AtteanX::Parser::Trig – Trig RDF Parser"
---

<p>AtteanX::Parser::Trig – Trig RDF Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::Trig version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser     = AtteanX::Parser::Trig-&gt;new( handler =&gt; sub {...}, base =&gt; $base_iri );
 
 # Parse data from a file-handle and handle triples in the 'handler' callback
 $parser-&gt;parse_cb_from_io( $fh );
 
 # Parse the given byte-string, and return an iterator of triples
 my $iter = $parser-&gt;parse_iter_from_bytes('&lt;s&gt; &lt;p&gt; 1, 2, 3 .');
 while (my $triple = $iter-&gt;next) {
   print $triple-&gt;as_string;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser for the Trig RDF format.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Parser, Attean::API::PushParser, &lt;Attean::API::AbbreviatingParser&gt;, and &lt;Attean::API::TripleParser&gt;.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;canonicalize&quot;</dt> 
<dd>A boolean indicating whether term values should be canonicalized during parsing.</dd>
</dl>  <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
