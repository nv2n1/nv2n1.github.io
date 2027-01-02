---
title: "RDF::RDFa::Parser::Config(3)"
name: "rdf-rdfa-parser-config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-rdfa-parser-config/"
description: "RDF::RDFa::Parser::Config – configuration sets for RDFa parser"
---

<p>RDF::RDFa::Parser::Config – configuration sets for RDFa parser</p> <h2>DESCRIPTION</h2>
<p>The third argument to the constructor for RDF::RDFa::Parser objects is a configuration set. This module provides such configuration sets.</p>
<p>Confguration sets are needed by the parser so that it knows how to handle certain features which vary between different host languages, or different RDFa versions.</p>
<p>All you need to know about is the constructor:</p>

<pre>  $config = RDF::RDFa::Parser::Config-&gt;new($host, $version, %options);
</pre>
<p>$host is the host language. Generally you would supply one of the following constants; the default is HOST_XHTML. Internet media types are accepted (e.g. 'text/html' or 'image/svg+xml'), but it's usually better to use a constant as some media types are shared (e.g. HTML4 and HTML5 both use the same media type).</p>
<ul> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_ATOM</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_DATARSS</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_HTML32</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_HTML4</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_HTML5</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_OPENDOCUMENT_XML</b> (Flat XML: &quot;FODT&quot;, &quot;FODS&quot;, etc)</li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_OPENDOCUMENT_ZIP</b> (&quot;ODT&quot;, &quot;ODS&quot;, etc)</li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_SVG</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_XHTML</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_XHTML5</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;HOST_XML</b></li>
</ul>
<p>$version is the RDFa version. Generally you would supply one of the following constants; the default is RDFA_LATEST.</p>
<ul> <li><b>RDF::RDFa::Parser::Config-&gt;RDFA_10</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;RDFA_11</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;RDFA_GUESS</b></li> <li><b>RDF::RDFa::Parser::Config-&gt;RDFA_LATEST</b></li>
</ul>
<p>Version guessing: the root element is inspected for an attribute 'version'. If this exists and matches /\bRDFa\s+(\d+\.\d+)\b/i then that is used as the version. Otherwise, the latest version is assumed.</p>
<p>%options is a hash of additional options to use which override the defaults. While many of these are useful, they probably also reduce conformance to the official RDFa specifications. The following options exist; defaults for XHTML+RDFa1.0 and XHTML+RDFa1.1 are shown in brackets.</p>
<ul> <li><b>alt_stylesheet</b> - magic rel=&quot;alternate stylesheet&quot;. [0]</li> <li><b>atom_elements</b> - process &lt;feed&gt; and &lt;entry&gt; specially. [0]</li> <li><b>atom_parser</b> - extract Atom 1.0 native semantics. [0]</li> <li><b>auto_config</b> - see section &quot;Auto Config&quot; [0]</li> <li><b>bookmark_start</b>, <b>bookmark_end</b>, <b>bookmark_name</b> - Elements to treat like OpenDocument's &lt;text:bookmark-start&gt; and &lt;text:bookmark-end&gt; element, and associated text:name attribute. Must set all three to use this feature. Use Clark Notation to specify namespaces. [all undef]</li> <li><b>cite_attr</b> - support @cite [0]</li> <li><b>datetime_attr</b> - support @datetime attribute and HTML5 &lt;time&gt; element. [0]</li> <li><b>default_profiles</b> - THIS OPTION IS NO LONGER SUPPORTED!</li> <li><b>dom_parser</b> - parser to use to turn a markup string into a DOM. 'html', 'opendocument' (i.e. zipped XML) or 'xml'. ['xml']</li> <li><b>embedded_rdfxml</b> - find plain RDF/XML chunks within document. 0=no, 1=handle, 2=skip. [0]</li> <li><b>full_uris</b> - support full URIs in CURIE-only attributes. [0, 1]</li> <li><b>graph</b> - enable support for named graphs. [0]</li> <li><b>graph_attr</b> - attribute to use for named graphs. Use Clark Notation to specify a namespace. ['graph']</li> <li><b>graph_type</b> - graph attribute behaviour ('id' or 'about'). ['about']</li> <li><b>graph_default</b> - default graph name. [undef]</li> <li><b>initial_context</b> - space-separated list of URIs, which must be keys in %RDF::RDFa::Parser::InitialContext::Known [?]</li> <li><b>inlist_attr</b> - support @inlist. [0, 1]</li> <li><b>longdesc_attr</b> - support @longdesc [0]</li> <li><b>lwp_ua</b> - an LWP::UserAgent to use for HTTP requests. [undef]</li> <li><b>ns</b> - namespace for RDFa attributes. [undef]</li> <li><b>prefix_attr</b> - support @prefix rather than just @xmlns:*. [0, 1]</li> <li><b>prefix_bare</b> - support CURIEs with no colon+suffix. [0]</li> <li><b>prefix_default</b> - URI for default prefix (e.g. rel=&quot;:foo&quot;). ['http://www.w3.org/1999/xhtml/vocab#']</li> <li><b>prefix_nocase</b> - DEPRECATED - shortcut for prefix_nocase_attr and prefix_nocase_xmlns.</li> <li><b>prefix_nocase_attr</b> - ignore case-sensitivity of CURIE prefixes defined via @prefix attribute. [0, 1]</li> <li><b>prefix_nocase_xmlns</b> - ignore case-sensitivity of CURIE prefixes defined via xmlns. [0, 1]</li> <li><b>profile_attr</b> - THIS OPTION IS NO LONGER SUPPORTED!</li> <li><b>profile_pi</b> - THIS OPTION IS NO LONGER SUPPORTED!</li> <li><b>property_resources</b> - @property works for resources [0, 1]</li> <li><b>role_attr</b> - support for XHTML @role [0]</li> <li><b>safe_anywhere</b> - allow Safe CURIEs in @rel/@rev/etc. [0, 1]</li> <li><b>safe_optional</b> - allow Unsafe CURIEs in @about/@resource. [0, 1]</li> <li><b>skolemize</b> - mint URIs instead of blank node identifiers. [0]</li> <li><b>src_sets_object</b> - @src sets object URI (like @href) [0, 1]</li> <li><b>tdb_service</b> - use thing-described-by.org to name some bnodes. [0]</li> <li><b>typeof_resources</b> - allow @typeof to occasionally apply to objects rather than subjects. [0, 1]</li> <li><b>user_agent</b> - a User-Agent header to use for HTTP requests. Ignored if lwp_ua is provided. [undef]</li> <li><b>use_rtnlx</b> - use RDF::Trine::Node::Literal::XML. 0=no, 1=if available. [0]</li> <li><b>value_attr</b> - support @value attribute (like @content) [0]</li> <li><b>vocab_attr</b> - support @vocab from RDFa 1.1. [0, 1]</li> <li><b>vocab_default</b> - default vocab URI (e.g. rel=&quot;foo&quot;). [undef]</li> <li><b>vocab_triple</b> - generate triple from @vocab. [0, 1]</li> <li><b>xhtml_base</b> - process &lt;base&gt; element. 0=no, 1=yes, 2=use it for RDF/XML too. [1]</li> <li><b>xhtml_elements</b> - process &lt;head&gt; and &lt;body&gt; specially. (Different special handling for XHTML+RDFa 1.0 and 1.1.) [1, 2]</li> <li><b>xhtml_lang</b> - support @lang rather than just @xml:lang. [0]</li> <li><b>xml_base</b> - support for 'xml:base' attribute. 0=only RDF/XML; 1=except @href/@src; 2=always. [0]</li> <li><b>xml_lang</b> - Support for 'xml:lang' attribute. [1]</li> <li><b>xmllit_default</b> - Generate XMLLiterals enthusiastically. [1, 0]</li> <li><b>xmllit_recurse</b> - Look for RDFa inside XMLLiterals. [0, 1]</li> <li><b>xmlns_attr</b> - Support for 'xmlns:foo' to define CURIE prefixes. [1]</li>
</ul>
<p>An alternative constructor &quot;tagsoup&quot; is provided with a useful set of options for dealing with content &quot;from the wild&quot;.</p> <h2>EXAMPLES</h2>
<p>The following full example parses RDFa 1.1 in an Atom document, also using the non-default 'atom_parser' option which parses native Atom elements into the graph too.</p>

<pre>  use RDF::RDFa::Parser;
  
  $config = RDF::RDFa::Parser::Config-&gt;new(
    RDF::RDFa::Parser::Config-&gt;HOST_ATOM,
    RDF::RDFa::Parser::Config-&gt;RDFA_11,
    atom_parser =&gt; 1,
    );
  $parser = RDF::RDFa::Parser-&gt;new_from_url($url, $config);
  $data   = $parser-&gt;graph;
</pre>
<p>The following configuration set parses XHTML+RDFa 1.1 while also parsing any RDF/XML chunks that are embedded in the document.</p>

<pre>  use RDF::RDFa::Parser::Config qw(HOST_XHTML RDFA_11);
  $config = RDF::RDFa::Parser::Config-&gt;new(
    HOST_XHTML, RDFA_11, embedded_rdfxml=&gt;1);
  $parser = RDF::RDFa::Parser-&gt;new_from_url($url, $config);
  $data   = $parser-&gt;graph;
</pre>
<p>The following config is good for dealing with (X)HTML content from the wild:</p>

<pre>  $config = RDF::RDFa::Parser::Config-&gt;tagsoup;
  $parser = RDF::RDFa::Parser-&gt;new_from_url($url, $config);
  $data   = $parser-&gt;graph;
</pre> <h2>SEE ALSO</h2>
<p>RDF::RDFa::Parser.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
