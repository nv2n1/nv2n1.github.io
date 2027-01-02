---
title: "RDF::RDFa::Generator(3)"
name: "rdf-rdfa-generator"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-rdfa-generator/"
description: "RDF::RDFa::Generator – Generate data for RDFa serialization"
---

<p>RDF::RDFa::Generator – Generate data for RDFa serialization</p> <h2>DESCRIPTION</h2> <h3>Constructor</h3>
<dl> 
<dt>&quot;$gen = RDF::RDFa::Generator-&gt;new(style =&gt; $style, %options)&quot;</dt> 
<dd>Creates a new generator object. $style is one of the following case-sensitive strings: 'HTML::Head' (the default), 'HTML::Hidden' or 'HTML::Pretty'. You can also construct an object like this:  <pre>  $gen = RDF::RDFa::Generator::HTML::Head-&gt;new(%options);
    </pre> <p>Options include:</p> </dd>
</dl> <ul> <li><b>base</b> - the base URL where the output data will be published. This allows in some cases for the generated RDFa to include relative URIs.</li> <li><b>data_context</b> - if non-null, an Attean Blank or IRI object or an RDF::Trine::Node which indicates the context (named graph) containing the data to generate RDFa for.</li> <li><b>namespacemap</b> - a URI::NamespaceMap object containing preferred CURIE prefixes. This is the preferred method, see note below.</li> <li><b>namespaces</b> - a {prefix=&gt;uri} hashref of preferred CURIE prefixes.</li> <li><b>ns</b> - a {uri=&gt;prefix} hashref of preferred CURIE prefixes. DEPRECATED - use <b>namespaces</b> instead.</li> <li><b>prefix_attr</b> - use the @prefix attribute for CURIE prefixes (RDFa 1.1 only). Boolean, defaults to false.</li> <li><b>safe_xml_literals</b> - prevents XML literals from injecting arbitrary XHTML into the output. Boolean, <b>defaults to FALSE</b>.</li> <li><b>title</b> - assign a &lt;title&gt; element for generated XHTML documents.</li> <li><b>version</b> - set generated RDFa version. Valid values are '1.0' (the default) or '1.1'.</li>
</ul>  <h3>Public Methods</h3>
<dl> 
<dt>&quot;$gen-&gt;create_document($model, %opts)&quot;</dt> 
<dd>Creates a new RDFa file containing triples. $model is an Attean::QuadModel (where the graph name is not used) object providing the triples. Returns an XML::LibXML::Document object suitable for serializing using its &quot;toString&quot; method. <p>If you're planning on serving the RDFa with the text/html media type, then it is recommended that you use HTML::HTML5::Writer to serialize the document rather than &quot;toString&quot;.</p> <p>Can also be called as a class method:</p>  <pre> $document = RDF::RDFa::Generator-&gt;create_document($model)
 # Same as:
 # $document = RDF::RDFa::Generator-&gt;new-&gt;create_document($model)
    </pre> <p>Options can also be passed as a HASH. This is typically used for style-specific options.</p> </dd> 
<dt>&quot;$gen-&gt;inject_document($document, $model)&quot;</dt> 
<dd>Injects an existing document with triples. $document is an XML::LibXML::Document to inject, or a well-formed XML string. $model is an Attean::QuadModel (where the graph name is not used) object providing the triples. Returns an XML::LibXML::Document object suitable for serializing using its &quot;toString&quot; method. <p>See &quot;create_document&quot; for information about serving the RDFa with the text/html media type.</p> <p>Can also be called as a class method. See &quot;create_document&quot; for details.</p> </dd> 
<dt>&quot;$gen-&gt;nodes($model)&quot;</dt> 
<dd>Provides triple-laden XML::LibXML::Elements to be added to a document. $model is an Attean::QuadModel (where the graph name is not used) object providing the triples. If called in list context, returns a list of XML::LibXML::Element objects which can be added to a document; otherwise returns an XML::LibXML::NodeList containing a list of such elements. <p>Can also be called as a class method. See &quot;create_document&quot; for details.</p> <p>The HTML::Pretty generator can be passed a couple of additional options:</p>  <pre>  $gen-&gt;nodes($model, notes_heading=&gt;'Additional Info', notes=&gt;\@notes);
    </pre> <p>The notes are a list of RDF::RDFa::Generator::HTML::Pretty::Note objects which are added as notes to the end of each subject's data.</p> </dd>
</dl> <h2>UPGRADING TO 0.200</h2>
<p>The recommended upgrade path is to migrate your application to use Attean rather than RDF::Trine as your RDF library. If that is not an option, you may continue to use RDF::Trine, by using a compatibility layer. If you are using this module directly, to upgrade from earlier releases, you would simply add</p>

<pre> use RDF::TrineX::Compatibility::Attean;
</pre>
<p>alongside the import of this module. It is in a separate distribution that needs to be installed. If you use the RDF::Trine::Serializer methods, you should instead use RDF::Trine::Serializer::RDFa.</p> <h2>NOTE</h2>
<p>Version 0.200 introduced a large number of changes to be compatible with both Attean and RDF::Trine. Some of these were backwards-incompatible, some were to support new features, such as the use of URI::NamespaceMap.</p> <h3>Backwards-incompatible changes</h3>
<p>The methods &quot;serialize_model_to_file&quot;, &quot;serialize_model_to_string&quot;, &quot;serialize_iterator_to_file&quot; and &quot;serialize_iterator_to_string&quot; that were provided for compatibility with the RDF::Trine::Serializer interface have been moved to a module RDF::Trine::Serializer::RDFa that has to be installed separately to use this with RDF::Trine.</p>
<p>&quot;data_context&quot; previously accepted a plain-text string URI. Now, it requires an appropriate object, as documented.</p>
<p>Since RDF 1.1 abandons untyped literals, this module also ceases to emit them.</p> <h3>Namespace mappings</h3>
<p>The way namespace mappings are handled have been rewritten. Now, the preferred method to add them is to pass an URI::NamespaceMap object to &quot;namespacemap&quot;. This will override any other options.</p>
<p>The namespace mappings for the following prefixes will always be added: &quot;rdfa&quot;, &quot;rdf&quot;, &quot;rdfs&quot; and &quot;xsd&quot;.</p>
<p>If URI::NamespaceMap is not used, but &quot;namespaces&quot; is given as a hashref of prefix-URI pairs, the pairs will be added. If neither are given, all mappings from RDF::NS::Curated, which includes all if RDFa Initial Context will be added. Finally, any pairs from the deprecated &quot;ns&quot; option will be added, but a warning will be emitted.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/kjetilk/p5-rdf-rdfa-generator/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>You may want to use the framework-specific frontends: RDF::Trine::Serializer::RDFa or AtteanX::Serializer::RDFa.</p>
<p>Other relevant modules:</p>
<p>HTML::HTML5::Writer, XML::LibXML, RDF::RDFa::Parser, RDF::Trine, URI::NamespaceMap, Attean.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2010 by Toby Inkster, 2017, 2018 Kjetil Kjernsmo</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8 or, at your option, any later version of Perl 5 you may have available.</p> <h3>Icons</h3>
<p>RDF::RDFa::Generator::HTML::Pretty uses the FamFamFam Silk icons; see &lt;http://famfamfam.com/lab/icons/silk/&gt;.</p>
