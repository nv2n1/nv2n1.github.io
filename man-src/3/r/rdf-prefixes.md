---
title: "RDF::Prefixes(3)"
name: "rdf-prefixes"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-prefixes/"
description: "RDF::Prefixes – simple way to turn URIs into QNames"
---

<p>RDF::Prefixes – simple way to turn URIs into QNames</p> <h2>SYNOPSIS</h2>
<pre><code> my $context = RDF::Prefixes-&gt;new;
 say $context-&gt;qname('http://purl.org/dc/terms/title');  # dc:title
 say $context-&gt;qname('http://example.net/rdf/dc#title'); # dc2:title
 say $context-&gt;turtle;  # @prefix dc: &lt;http://purl.org/dc/terms/&gt; .
                        # @prefix dc2: &lt;http://example.net/rdf/dc#&gt; .</code></pre><h2>DESCRIPTION</h2>
<p>This module is not so much for managing namespaces/prefixes in code (see RDF::Trine::NamespaceMap for that), but as a helper for code that serialises data using namespaces.</p>
<p>It generates pretty prefixes, reducing &quot;http://purl.org/dc/terms/&quot; to &quot;dc&quot; rather than something too generic like like &quot;ns01&quot;, and provides a context for keeping track of namespaces already used, so that when &quot;http://purl.org/dc/elements/1.1/&quot; is encountered, it won't stomp on the previous definition of &quot;dc&quot;.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(\%suggestions, \%options)&quot;</dt> 
<dd>Creates a new RDF prefix context. <p>Suggestions for prefix mappings may be given, but there's no guarantee that they'll be used.</p> <p>The only option right now is 'syntax' that is used by the to_string method.</p> <p>Both hashrefs are optional.</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>get_prefix($uri)</dt> 
<dd>Gets the prefix associated with a URI. e.g. get_prefix('http://purl.org/dc/terms/') might return 'dc'.</dd> 
<dt>get_qname($uri)</dt> 
<dd>Gets a QName for a URI. e.g. get_qname('http://purl.org/dc/terms/title') might return 'dc:title'. <p>Some URIs cannot be converted to QNames. In these cases, undef is returned.</p> </dd> 
<dt>get_curie($uri)</dt> 
<dd>As per &quot;get_qname&quot;, but allows for more relaxed return values, suitable for RDFa, Turtle or Notation 3, but not RDF/XML. Should never need to return undef.</dd> 
<dt>preview_prefix($uri), preview_qname($uri), preview_curie($uri)</dt> 
<dd>As per the &quot;get&quot; versions of these methods, but doesn't modify the context.</dd> 
<dt>&quot;to_hashref&quot;</dt> 
<dd>Returns a hashref of prefix mappings used so far. This is not especially necessary as the object may be treated as a hashref directly:  <pre>  foreach my $prefix (keys %$context)
  {
    printf(&quot;%s =&gt; %s\n&quot;, $prefix, $context-&gt;{$prefix});
  }
    </pre> </dd> 
<dt>&quot;TO_JSON&quot;</dt> 
<dd>A synonym for to_hashref, provided for the benefit of the JSON package.</dd> 
<dt>&quot;rdfa&quot;</dt> 
<dd>Return the same data as &quot;to_hashref&quot;, but as a string suitable for placing in an RDFa 1.1 prefix attribute.</dd> 
<dt>&quot;sparql&quot;</dt> 
<dd>Return the same data as &quot;to_hashref&quot;, but as a string suitable for prefixing a SPARQL query.</dd> 
<dt>&quot;turtle&quot;</dt> 
<dd>Return the same data as &quot;to_hashref&quot;, but as a string suitable for prefixing a Turtle or Notation 3 file.</dd> 
<dt>&quot;xmlns&quot;</dt> 
<dd>Return the same data as &quot;to_hashref&quot;, but as a string of xmlns attributes, suitable for use with RDF/XML or RDFa.</dd> 
<dt>&quot;to_string&quot;</dt> 
<dd>Calls either &quot;rdfa&quot;, &quot;sparql&quot;, &quot;turtle&quot; (the default) or &quot;xmlns&quot;, based on the 'syntax' option passed to the constructor. This module overloads the stringification operator, so explicitly calling to_string is rarely necessary.  <pre> my $context  = RDF::Prefixes-&gt;new({}, {syntax=&gt;'turtle'});
 my $dc_title = 'http://purl.org/dc/terms/title';
 print &quot;# Prefixes\n&quot; . $context;
    </pre> </dd>
</dl> <h3>Internationalisation</h3>
<p>Strings passed to and from this module are expected to be utf8 character strings, not byte strings. This is not explicitly checked for, but will be checked in a future version, so be warned!</p>
<p>URIs containing non-Latin characters should &quot;just work&quot;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010-2013 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
