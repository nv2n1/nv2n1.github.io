---
title: "AtteanX::Parser::NQuads(3)"
name: "atteanx-parser-nquads"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-nquads/"
description: "AtteanX::Parser::NQuads – N-Quads Parser"
---

<p>AtteanX::Parser::NQuads – N-Quads Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::NQuads version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser = Attean-&gt;get_parser('NQuads')-&gt;new();
 # Parse data from a file-handle and handle quads in the 'handler' callback
 $parser-&gt;parse_cb_from_io( $fh );
 
 # Parse the given byte-string, and return an iterator of quads
 my $iter = $parser-&gt;parse_iter_from_bytes('&lt;http://example.org/subject&gt; &lt;tag:example.org:predicate&gt; "object" &lt;http://example.org/graph&gt; .');
 while (my $quad = $iter-&gt;next) {
   print $quad-&gt;as_string;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a parser for the N-Quads format.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Parser, Attean::API::PullParser and &lt;Attean::API::MixedStatementParser&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>parse_iter_from_io( $fh )</dt> 
<dd>Returns an Attean::API::Iterator that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_iter_from_bytes( $data )</dt> 
<dd>Returns an Attean::API::Iterator that result from parsing the data read from the UTF-8 encoded byte string $data.</dd> 
<dt>&quot;canonical_media_type&quot;</dt> 
<dd>Returns the canonical media type for N-Quads: application/n-quads.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types that may be parsed with the N-Triples parser: application/n-quads.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions that may be parsed with the parser.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
