---
title: "AtteanX::Parser::SPARQLLex(3)"
name: "atteanx-parser-sparqllex"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-sparqllex/"
description: "AtteanX::Parser::SPARQLLex – SPARQL Lexer"
---

<p>AtteanX::Parser::SPARQLLex – SPARQL Lexer</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::SPARQLLex version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;handled_type&quot;</dt> 
 
<dt>&quot;extend&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;file_extensions&quot;</dt> 
<dd>Returns a list of file extensions that may be parsed with the parser.</dd> 
<dt>parse_iter_from_bytes( $data )</dt> 
<dd>Returns an iterator of SPARQL tokens that result from parsing the SPARQL query/update read from the UTF-8 encoded byte string $data.</dd> 
<dt>parse_iter_from_io( $fh )</dt> 
<dd>Returns an iterator of SPARQL tokens that result from parsing the SPARQL query/update read from the IO::Handle object $fh.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
