---
title: "RDF::TrineX::Functions(3)"
name: "rdf-trinex-functions"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trinex-functions/"
description: "RDF::TrineX::Functions – some shortcut functions for RDF::Trine's object-oriented interface"
---

<p>RDF::TrineX::Functions – some shortcut functions for RDF::Trine's object-oriented interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::TrineX::Functions -all;
  
  my $model = model();
  parse('/tmp/mydata.rdf', into =&gt; $model);
  
  $model-&gt;add_statement(statement(
      iri('http://example.com/'),
      iri('http://purl.org/dc/terms/title'),
      "An Example",
  ));
  
  print RDF::Trine::Serializer
      -&gt; new('Turtle')
      -&gt; serialize_model_to_string($model);</code></pre><h2>DESCRIPTION</h2>
<p>This is a replacement for the venerable RDF::TrineShortcuts. Not a drop-in replacement. It has fewer features, fewer dependencies, less hackishness, less magic and fewer places it can go wrong.</p>
<p>It uses Sub::Exporter, which allows exported functions to be renamed easily:</p>

<pre>  use RDF::TrineX::Functions
    parse =&gt; { -as =&gt; 'parse_rdf' };
</pre> <h3>Functions</h3>
<dl> 
<dt>&quot;iri&quot;, &quot;literal&quot;, &quot;blank&quot;, &quot;variable&quot;</dt> 
<dd>As per the similarly named functions exported by RDF::Trine itself. <p>These are wrapped with a very tiny bit of DWIMmery. A blessed URI object passed to &quot;iri&quot; will be handled properly; a blessed URI object passed to &quot;literal&quot; will default the datatype to xsd:anyURI. A string starting with &quot;_:&quot; passed to either &quot;iri&quot; or &quot;blank&quot; will correctly create a blank node. A string starting with &quot;?&quot; passed to either &quot;blank&quot; or &quot;variable&quot; will correctly create a variable. If any of them are passed an existing RDF::Trine::Node, it will be passed through untouched.</p> <p>Other than that, no magic.</p> </dd> 
<dt>&quot;curie&quot;</dt> 
<dd>Like &quot;iri&quot; but passes strings through RDF::NS::Trine.</dd> 
<dt>statement(@nodes)</dt> 
<dd>As per the similarly named function exported by RDF::Trine itself. <p>Again, a tiny bit of DWIMmery: blessed URI objects are passed through &quot;iri&quot; and unblessed scalars (i.e. strings) are assumed to be literals.</p> </dd> 
<dt>&quot;store&quot;</dt> 
<dd>As per the similarly named function exported by RDF::Trine itself.</dd> 
<dt>&quot;model&quot;</dt> 
<dd>Returns a new RDF::Trine::Model. May be passed a store as a parameter.</dd> 
<dt>&quot;parse($source, %options)&quot;</dt> 
<dd>Parses the source and returns an RDF::Trine::Model. The source may be:</dd>
</dl> <ul> <li>a URI <p>A string URI, blessed URI object or RDF::Trine::Node::Resource, which will be retrieved and parsed.</p> </li> <li>a file <p>A filehandle, Path::Class::File, IO::All, IO::Handle object, or the name of an existing file (i.e. a scalar string). The file will be read and parsed.</p> <p>Except in the case of Path::Class::File, IO::All and strings, you need to tell the &quot;parse&quot; function what parser to use, and what base URI to use.</p> </li> <li>a string <p>You need to tell the &quot;parse&quot; function what parser to use, and what base URI to use.</p> </li> <li>a model or store <p>An existing model or store, which will just be returned as-is.</p> </li> <li>undef <p>Returns an empty model.</p> </li>
</ul> <p>The &quot;parser&quot; option can be used to provide a blessed RDF::Trine::Parser object to use; the &quot;type&quot; option can be used instead to provide a media type hint. The &quot;base&quot; option provides the base URI. The &quot;model&quot; option can be used to tell this function to parse into an existing model rather than returning a new one. The &quot;graph&quot; option may be used to provide a graph URI.</p>
<p>&quot;into&quot; is an alias for &quot;model&quot;; &quot;type&quot;, &quot;using&quot; and &quot;as&quot; are aliases for &quot;parser&quot;; &quot;context&quot; is an alias for &quot;graph&quot;.</p>
<p>Examples:</p>

<pre>  my $model = parse('/tmp/data.ttl', as =&gt; 'Turtle');
  my $data   = iri('http://example.com/data.nt');
  my $parser = RDF::Trine::Parser::NTriples-&gt;new;
  my $model  = model();
  
  parse($data, using =&gt; $parser, into =&gt; $model);
</pre> <dl> 
<dt>&quot;serialize($data, %options)&quot;</dt> 
<dd>Serializes the data (which can be an RDF::Trine::Model or an RDF::Trine::Iterator) and returns it as a string. <p>The &quot;serializer&quot; option can be used to provide a blessed RDF::Trine::Serializer object to use; the &quot;type&quot; option can be used instead to provide a type hint. The &quot;output&quot; option can be used to provide a filehandle, IO::All, Path::Class::File or file name to write to instead of returning the results as a string.</p> <p>&quot;to&quot; and &quot;file&quot; are aliases for &quot;output&quot;; &quot;type&quot;, &quot;using&quot; and &quot;as&quot; are aliases for &quot;serializer&quot;.</p> <p>Examples:</p>  <pre>  print serialize($model, as =&gt; 'Turtle');
  my $file = Path::Class::File-&gt;new('/tmp/data.nt');
  serialize($iterator, to =&gt; $file, as =&gt; 'NTriples');
    </pre> </dd>
</dl> <h3>Array References</h3>
<p>In addition to the above interface, each function supports being called with a single arrayref argument. In those cases, the arrayref is dereferenced into an array, and treated as a list of arguments. That is, the following are equivalent:</p>

<pre>  foo($bar, $baz);
  foo([$bar, $baz]);
</pre>
<p>This is handy if you're writing a module of your own and wish to accept some RDF data:</p>

<pre>  sub my_method {
    my ($self, $rdf, $foo) = @_;
    $rdf = parse($rdf);
    
    ....
  }
</pre>
<p>Your method can now be called like this:</p>

<pre>  $object-&gt;my_method($model, 'foo');
  
  $object-&gt;my_method($url, 'foo');
  
  $object-&gt;my_method(
      [ $filehandle, as =&gt; 'Turtle', base =&gt; $uri ],
      'foo',
  );
</pre> <h3>Export</h3>
<p>By default, nothing is exported. You need to request things:</p>

<pre>  use RDF::TrineX::Functions qw&lt; iri literal blank statement model &gt;;
</pre>
<p>Thanks to Sub::Exporter, you can rename functions:</p>

<pre>  use RDF::TrineX::Functions
    qw&lt; literal statement model &gt;,
    blank =&gt; { -as =&gt; 'bnode' },
    iri   =&gt; { -as =&gt; 'resource' };
</pre>
<p>If you want to export everything, you can do:</p>

<pre>  use RDF::TrineX::Functions -all;
</pre>
<p>To export just the functions which generate RDF::Trine::Node objects:</p>

<pre>  use RDF::TrineX::Functions -nodes;
</pre>
<p>Or maybe even:</p>

<pre>  use RDF::TrineX::Functions -nodes =&gt; { -suffix =&gt; '_node' };
</pre>
<p>If you want to export something roughly compatible with the old RDF::TrineShortcuts, then there's:</p>

<pre>  use RDF::TrineX::Functions -shortcuts;
</pre>
<p>When exporting the &quot;serialize&quot; function you may set a default format:</p>

<pre>  use RDF::TrineX::Functions
      serialize =&gt; { -type =&gt; 'NTriples' };
</pre>
<p>This will be used when &quot;serialize&quot; is called with no explicit type given.</p> <h3>Pseudo-OO interface</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>This acts as a constructor, returning a new RDF::TrineX::Functions object.</dd>
</dl>
<p>All the normal functions can be called as methods:</p>

<pre> my $R = RDF::TrineX::Functions-&gt;new;
 my $model = $R-&gt;model;
</pre>
<p>There's no real advantage to using this module as an object, but it can help you avoid namespace pollution.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=RDF-TrineX-Functions&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine, RDF::QueryX::Lazy, RDF::NS.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
