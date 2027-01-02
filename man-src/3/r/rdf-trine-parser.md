---
title: "RDF::Trine::Parser(3)"
name: "rdf-trine-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-parser/"
description: "RDF::Trine::Parser – RDF Parser class"
---

<p>RDF::Trine::Parser – RDF Parser class</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Parser version 1.019</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Trine::Parser;
 
 RDF::Trine::Parser-&gt;parse_url_into_model( $url, $model );
 
 my $parser     = RDF::Trine::Parser-&gt;new( 'turtle' );
 $parser-&gt;parse_into_model( $base_uri, $rdf, $model );
 
 $parser-&gt;parse_file_into_model( $base_uri, 'data.ttl', $model );</code></pre><h2>DESCRIPTION</h2>
<p>RDF::Trine::Parser is a base class for RDF parsers. It may be used as a factory class for constructing parser objects by name or media type with the &quot;new&quot; method, or used to abstract away the logic of choosing a parser based on the media type of RDF content retrieved over the network with the &quot;parse_url_into_model&quot; method.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;media_type&quot;</dt> 
<dd>Returns the canonical media type associated with this parser.</dd> 
<dt>&quot;media_types&quot;</dt> 
<dd>Returns the media types associated with this parser.</dd> 
<dt>&quot;parser_by_media_type ( $media_type )&quot;</dt> 
<dd>Returns the parser class appropriate for parsing content of the specified media type. Returns undef if not appropriate parser is found.</dd> 
<dt>&quot;guess_parser_by_filename ( $filename )&quot;</dt> 
<dd>Returns the best-guess parser class to parse a file with the given filename. Defaults to RDF::Trine::Parser::RDFXML if not appropriate parser is found.</dd> 
<dt>&quot;new ( $parser_name, @args )&quot;</dt> 
<dd>Returns a new RDF::Trine::Parser object for the parser with the specified name (e.g. &quot;rdfxml&quot; or &quot;turtle&quot;). If no parser with the specified name is found, throws a RDF::Trine::Error::ParserError exception. <p>Any @args will be passed through to the format-specific parser constructor.</p> <p>If @args contains the key-value pair &quot;(canonicalize =&gt; 1)&quot;, literal value canonicalization will be attempted during parsing with warnings being emitted for invalid lexical forms for recognized datatypes.</p> </dd> 
<dt>&quot;parse_url_into_model ( $url, $model [, %args] )&quot;</dt> 
<dd>Retrieves the content from $url and attempts to parse the resulting RDF into $model using a parser chosen by the associated content media type. <p>If %args contains a 'content_cb' key with a CODE reference value, that callback function will be called after a successful response as:</p>  <pre> $content_cb-&gt;( $url, $content, $http_response_object )
    </pre> <p>If %args contains a 'useragent' key with a LWP::UserAgent object value, that object is used to retrieve the requested URL without any configuration (such as setting the Accept: header) which would ordinarily take place. Otherwise, the default user agent (&quot;default_useragent&quot; in RDF::Trine) is cloned and configured to retrieve content that will be acceptable to any available parser.</p> </dd> 
<dt>&quot;parse_url ( $url, \&amp;handler [, %args] )&quot;</dt> 
<dd>Retrieves the content from $url and attempts to parse the resulting RDF. For each parsed RDF triple that is parsed, &amp;handler will be called with the triple as an argument. Otherwise, this method acts just like &quot;parse_url_into_model&quot;.</dd> 
<dt>&quot;parse_into_model ( $base_uri, $data, $model [, context =&gt; $context] )&quot;</dt> 
<dd>Parses the bytes in $data, using the given $base_uri. For each RDF statement parsed, will call &quot;$model-&gt;add_statement( $statement )&quot;.</dd> 
<dt>&quot;parse_file_into_model ( $base_uri, $fh, $model [, context =&gt; $context] )&quot;</dt> 
<dd>Parses all data read from the filehandle or file $fh, using the given $base_uri. For each RDF statement parsed, will call &quot;$model-&gt;add_statement( $statement )&quot;.</dd> 
<dt>&quot;parse_file ( $base_uri, $fh, $handler )&quot;</dt> 
<dd>Parses all data read from the filehandle or file $fh, using the given $base_uri. If $fh is a filename, this method can guess the associated parse. For each RDF statement parsed, $handler-&gt;( $st ) is called.</dd> 
<dt>&quot;parse ( $base_uri, $rdf, \&amp;handler )&quot;</dt> 
 
<dt>&quot;new_bnode_prefix ()&quot;</dt> 
<dd>Returns a new prefix to be used in the construction of blank node identifiers. If either Data::UUID or UUID::Tiny are available, they are used to construct a globally unique bnode prefix. Otherwise, an empty string is returned.</dd> 
<dt>&quot;default_accept_header&quot;</dt> 
<dd>Returns the default HTTP Accept header value used in requesting RDF content (e.g. in &quot;parse_url_into_model&quot;) that may be parsed by one of the available RDF::Trine::Parser subclasses. <p>By default, RDF/XML and Turtle are preferred over other media types.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
