---
title: "RDF::NS::Curated(3)"
name: "rdf-ns-curated"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-ns-curated/"
description: "RDF::NS::Curated – A curated set of RDF prefixes"
---

<p>RDF::NS::Curated – A curated set of RDF prefixes</p> <h2>SYNOPSIS</h2>
<pre><code>  my $ns = RDF::NS::Curated-&gt;new;
  print $ns-&gt;uri('foaf'); # prints http://xmlns.com/foaf/0.1/
  print $ns-&gt;prefix('http://schema.org/'); # prints schema</code></pre><h2>DESCRIPTION</h2>
<p>This contains a list of 62 prefix and URI pairs that are commonly used in RDF. The intention is that prefixes in this list can be safely used in code that has a long lifetime. The list has been derived mostly from W3C standards documents, but also some popularity lists. See the source code of this package for the full list.</p>
<p>It is intended to be used with e.g. URI::NamespaceMap.</p> <h3>Methods</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Constructor. Takes no arguments.</dd> 
<dt>uri($prefix)</dt> 
<dd>This will return the URI (as a plain string) of the supplied prefix or &quot;undef&quot; if it is not registered.</dd> 
<dt>prefix($uri)</dt> 
<dd>This will return the prefix corresponding to the supplied URI string or &quot;undef&quot; if it is not registered.</dd> 
<dt>qname($uri)</dt> 
<dd>This will return the qualified name corresponding to the supplied URI string or &quot;undef&quot; if it is not registered. In scalar context, it will return the prefix and local name with a colon, and list context, a two-element array containing prefix and local name. <p>For example &quot;http://purl.org/dc/terms/name&quot; will return &quot;dc:name&quot; in scalar context and &quot;('dc', 'name')&quot; in list context.</p> </dd> 
<dt>&quot;all&quot;</dt> 
<dd>This will return a hashref with all prefix and URI pairs.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/perlrdf/p5-rdf-ns-curated/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>RDF::NS, XML::CommonNS, RDF::Prefixes.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;.</p> <h2>CONTRIBUTORS</h2>
<p>Harald Jörg</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015, 2017, 2018, 2023 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
