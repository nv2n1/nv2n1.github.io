---
title: "AtteanX::Parser::SPARQL(3)"
name: "atteanx-parser-sparql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-parser-sparql/"
description: "AtteanX::Parser::SPARQL – SPARQL 1.1 Parser."
---

<p>AtteanX::Parser::SPARQL – SPARQL 1.1 Parser.</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Parser::SPARQL version 0.035.</p> <h2>SYNOPSIS</h2>
<pre><code> use AtteanX::Parser::SPARQL;
 my $algbrea = AtteanX::Parser::SPARQL-&gt;parse($sparql);
 # or:
 my $parser     = AtteanX::Parser::SPARQL-&gt;new();
 my ($algebra) = $parser-&gt;parse_list_from_bytes($sparql);
 
 # or to allow parsing of SPARQL 1.1 Updates:
 
 my $algbrea = AtteanX::Parser::SPARQL-&gt;parse_update($sparql);
 # or:
 my $parser = AtteanX::Parser::SPARQL-&gt;new(update =&gt; 1);
 my ($algebra) = $parser-&gt;parse_list_from_bytes($sparql);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a recursive-descent parser for SPARQL 1.1 using the AtteanX::Parser::SPARQLLex tokenizer. Successful parsing results in an object whose type is one of: Attean::Algebra::Query, Attean::Algebra::Update, or Attean::Algebra::Sequence.</p> <h2>ROLES</h2>
<p>This class consumes Attean::API::Parser, Attean::API::AtOnceParser, and Attean::API::AbbreviatingParser.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;canonical_media_type&quot;</dt> 
 
<dt>&quot;media_types&quot;</dt> 
 
<dt>&quot;file_extensions&quot;</dt> 
 
<dt>&quot;handled_type&quot;</dt> 
 
<dt>&quot;lexer&quot;</dt> 
 
<dt>&quot;args&quot;</dt> 
 
<dt>&quot;build&quot;</dt> 
 
<dt>&quot;update&quot;</dt> 
 
<dt>&quot;namespaces&quot;</dt> 
 
<dt>&quot;baseURI&quot;</dt> 
 
<dt>&quot;filters&quot;</dt> 
 
<dt>&quot;blank_nodes&quot;</dt> 
 
<dt>&quot;has_blank_nodes_map&quot;</dt> 

</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;parse ( $sparql )&quot;</dt> 
<dd>Parse the $sparql query string and return the resulting Attean::API::Algebra object.</dd> 
<dt>&quot;parse_update ( $sparql )&quot;</dt> 
<dd>Parse the $sparql update string and return the resulting Attean::API::Algebra object.</dd> 
<dt>parse_list_from_io( $fh )</dt> 
 
<dt>parse_list_from_bytes( $bytes )</dt> 
 
<dt>&quot;parse_nodes ( $string )&quot;</dt> 
<dd>Returns a list of Attean::API::Term or Attean::API::Variable objects, parsed in SPARQL syntax from the supplied $string. Parsing is ended either upon seeing a DOT, or reaching the end of the string.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns the error encountered during the last parse.</dd> 
<dt>&quot;new_binary_expression ( $operator, @operands )&quot;</dt> 
<dd>Returns a new binary expression structure.</dd> 
<dt>&quot;new_function_expression ( $function, @operands )&quot;</dt> 
<dd>Returns a new function expression structure.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
