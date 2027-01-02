---
title: "RDF::LinkedData(3)"
name: "rdf-linkeddata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-linkeddata/"
description: "RDF::LinkedData – A Linked Data server implementation"
---

<p>RDF::LinkedData – A Linked Data server implementation</p> <h2>VERSION</h2>
<p>Version 1.940</p> <h2>SYNOPSIS</h2>
<p>For just setting this up and get it to run, you would just use the "linked_data.psgi" script in this distribution. The usage of that is documented in Plack::App::RDF::LinkedData, with the README being a quick start guide. If you want to try and use this directly, you'd do stuff like:</p><pre><code>        my $ld = RDF::LinkedData-&gt;new(store =&gt; $config-&gt;{store},
                                 endpoint_config =&gt; $config-&gt;{endpoint},
                                 base_uri =&gt; $config-&gt;{base_uri}
                                );
        $ld-&gt;namespaces($config-&gt;{namespaces}) if ($config-&gt;{namespaces});
        $ld-&gt;request($req);
        return $ld-&gt;response($uri)-&gt;finalize;</code></pre><p>See Plack::App::RDF::LinkedData for a complete example.</p><h2>DESCRIPTION</h2>
<p>This module is used to create a Linked Data server that can serve RDF data out of an RDF::Trine::Model. It will look up URIs in the model and do the right thing (known as the 303 dance) and mint URLs for that, as well as perform content negotiation. Thus, you can concentrate on URIs for your things, and you need not be concerned about minting URLs for the pages to serve it. In addition, optional modules can provide other important functionality: Cross-origin resource sharing, VoID description, cache headers, SPARQL Endpoint, Triple Pattern Fragments, etc. As such, it encompasses a fair share of Semantic Web best practices, but possibly not in a very flexible &quot;Big Data&quot; manner.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( store =&gt; $store, model =&gt; $model, base_uri =&gt; $base_uri, hypermedia =&gt; 1, namespaces_as_vocabularies =&gt; 1, request =&gt; $request, endpoint_config =&gt; $endpoint_config, void_config =&gt; $void_config, writes_enabled =&gt; 0 )&quot;</dt> 
<dd>Creates a new handler object based on the named parameters, given a store config (recommended usage is to pass a hashref of the type that can be passed to RDF::Trine::Store-&gt;new_with_config, but a simple string can also be used) or a model and a base URI. Optionally, you may pass a Plack::Request object (which must be passed before you call &quot;content&quot;) and an &quot;endpoint_config&quot; hashref if you want to have a SPARQL Endpoint running using the recommended module RDF::Endpoint. <p>This module can also provide additional triples to turn the response into a hypermedia type. If you don't want this, set the &quot;hypermedia&quot; argument to false. Currently this entails setting the SPARQL endpoint and vocabularies used using the VoID vocabulary &lt;http://vocab.deri.ie/void&gt;.</p> <p>Finally, it can provide experimental Triple Pattern Fragments &lt;http://www.hydra-cg.com/spec/latest/triple-pattern-fragments/&gt; support.</p> <p>Read-write support is even more experimental, and is provided by RDF::LinkedData::RWHypermedia.</p> </dd> 
<dt>&quot;BUILD&quot;</dt> 
<dd>Called by Moo to initialize an object.</dd> 
<dt>&quot;BUILDARGS&quot;</dt> 
<dd>Called by Moo to ensure that some attributes can be left unset.</dd> 
<dt>&quot;model&quot;</dt> 
<dd>The model that contains the entire database of linked data. This method returns a RDF::Trine::Model object.</dd> 
<dt>&quot;response_model&quot;</dt> 
<dd>This model contains response, it is used to build the response to one particular request. This method returns a RDF::Trine::Model object of a temporary model.</dd> 
<dt>&quot;base_uri&quot;</dt> 
<dd>Returns or sets the base URI for this handler.</dd> 
<dt>&quot;writes_enabled&quot;</dt> 
<dd>Attribute that indicates whether write operations are permitted.</dd> 
<dt>&quot;does_read_operation&quot;</dt> 
<dd>Returns or sets whether the current request is a read operation.</dd> 
<dt>&quot;request ( [ $request ] )&quot;</dt> 
<dd>Returns the Plack::Request object, if it exists; or sets it if a Plack::Request object is given as parameter.</dd> 
<dt>&quot;current_etag&quot;</dt> 
<dd>Returns the current Etag of the model suitable for use in a HTTP header. This is a read-only attribute.</dd> 
<dt>&quot;last_etag&quot;, &quot;has_last_etag&quot;</dt> 
<dd>Returns or sets the last Etag of so that changes to the model can be detected.</dd> 
<dt>namespaces ( $namespace_map )</dt> 
<dd>Gets or sets the namespaces that some serializers use for pretty-printing. Should be handed a URI::NamespaceMap object.</dd> 
<dt>&quot;response ( $uri )&quot;</dt> 
<dd>Will look up what to do with the given URI object and populate the response object.</dd> 
<dt>&quot;helper_properties ( )&quot;</dt> 
<dd>Returns the RDF::Helper::Properties object. if it exists; or sets it if an RDF::Helper::Properties object is given as a parameter.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns or sets the type of result to return, i.e. &quot;page&quot;, in the case of a human-intended page or &quot;data&quot; for machine consumption, or an empty string if it is an actual resource URI that should be redirected.</dd> 
<dt>&quot;my_node&quot;</dt> 
<dd>A node for the requested URI. This node is typically used as the subject to find which statements to return as data. This expects to get a URI object containing the full URI of the node.</dd> 
<dt>&quot;count ( $node)&quot;</dt> 
<dd>Returns the number of statements that has the $node as subject, or all if $node is undef.</dd> 
<dt>&quot;endpoint ( [ $endpoint ] )&quot;</dt> 
<dd>Returns the RDF::Endpoint object if it exists or sets it if a RDF::Endpoint object is given as parameter. In most cases, it will be created for you if you pass a &quot;endpoint_config&quot; hashref to the constructor, so you would most likely not use this method.</dd> 
<dt>&quot;void ( [ $voidg ] )&quot;</dt> 
<dd>Returns the RDF::Generator::Void object, if it exists; or sets it if an RDF::Generator::Void object is given as parameter. Like &quot;endpoint&quot;, it will be created for you if you pass a &quot;void_config&quot; hashref to the constructor, so you would most likely not use this method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo, &quot;&lt;kjetilk@cpan.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Toby Inkster</p> <h2>BUGS</h2>
<p>Please report any bugs using github &lt;https://github.com/kjetilk/RDF-LinkedData/issues&gt;</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc RDF::LinkedData
</pre>
<p>The perlrdf IRC channel is the right place to seek help and discuss this module:</p>
<p>&lt;irc://irc.perl.org/#perlrdf&gt;</p> <h2>TODO</h2>
<p>This module does what it is supposed to do rather well and has thus reached the 1.0 milestone. To support a wider variety of use cases, the current module isn't flexible enough, so future versions will need substantial changes, but the version number is intended to reflect that.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>This module was started by Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot; for RDF::LinkedData::Apache, but has been almost totally rewritten.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2010 Gregory Todd Williams</p>
<p>Copyright 2010 ABC Startsiden AS</p>
<p>Copyright 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018 Kjetil Kjernsmo</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
