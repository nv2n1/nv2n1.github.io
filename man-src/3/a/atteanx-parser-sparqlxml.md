---
title: "AtteanX::Parser::SPARQLXML(3)"
name: "atteanx-parser-sparqlxml"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-sparqlxml/"
description: "AtteanX::Parser::SPARQLXML – SPARQL XML Parser"
---

<p>AtteanX::Parser::SPARQLXML – SPARQL XML Parser</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::SPARQLXML version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;
 my $parser = Attean-&gt;get_parser('SPARQLXML')-&gt;new();
 $parser-&gt;parse_cb_from_io( $fh );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
<dd>Returns the canonical media type for SPARQL XML: application/sparql-results+xml.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns a list of media types that may be parsed with the SPARQL XML parser: application/sparql-results+xml.</dd> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions that may be parsed with the parser.</dd> 
<dt>parse_cb_from_io( $fh )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_cb_from_bytes( $data )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each Attean::API::Binding object that result from parsing the data read from the UTF-8 encoded byte string $data.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
