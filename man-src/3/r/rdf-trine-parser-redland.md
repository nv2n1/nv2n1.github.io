---
title: "RDF::Trine::Parser::Redland(3)"
name: "rdf-trine-parser-redland"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser-redland/"
description: "RDF::Trine::Parser::Redland – RDF Parser using the Redland library"
---

<p>RDF::Trine::Parser::Redland – RDF Parser using the Redland library</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser::Redland version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 use RDF::Trine::Parser::Redland; # to overwrite internal dispatcher
 # Redland does turtle, ntriples, trig and rdfa as well
 my $parser = RDF::Trine::Parser-&gt;new( 'rdfxml' );
 $parser-&gt;parse_into_model( $base_uri, $data, $model );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::Parser class.</p>
<dl> 
<dt>&quot;new ( options =&gt; \%options )&quot;</dt> 
<dd>Returns a new Redland parser object with the supplied options. Use the &quot;name&quot; option to tell Redland which parser it should use.</dd> 
<dt>&quot;parse_into_model ( $base_uri, $data, $model [, context =&gt; $context] )&quot;</dt> 
<dd>Parses the bytes in $data, using the given $base_uri. For each RDF statement parsed, will call &quot;$model-&gt;add_statement( $statement )&quot;.</dd> 
<dt>&quot;parse ( $base_uri, $rdf, \&amp;handler )&quot;</dt> 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Set &quot;RDFTRINE_NO_REDLAND&quot; to something true to disable the Redland parsers.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
