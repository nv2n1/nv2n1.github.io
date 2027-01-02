---
title: "RDF::Trine::Iterator::SAXHandler(3)"
name: "rdf-trine-iterator-saxhandler"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-iterator-saxhandler/"
description: "RDF::Trine::Iterator::SAXHandler – SAX Handler for parsing SPARQL XML Results format"
---

<p>RDF::Trine::Iterator::SAXHandler – SAX Handler for parsing SPARQL XML Results format</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Iterator::SAXHandler version 1.019</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered unstable. In the future, this module may change in backwards-incompatible ways, or be removed entirely. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::Trine::Iterator::SAXHandler;
    my $handler = RDF::Trine::Iterator::SAXHandler-&gt;new();
    my $p = XML::SAX::ParserFactory-&gt;parser(Handler =&gt; $handler);
    $p-&gt;parse_file( $string );
    my $iter = $handler-&gt;iterator;</code></pre><h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the XML::SAX::Base class.</p>
<dl> 
<dt>&quot;new ( [ \&amp;handler ] )&quot;</dt> 
<dd>Returns a new XML::SAX handler object. If &amp;handler is supplied, it will be called with a variable bindings object as each is parsed, bypassing the normal process of collecting the results for retrieval via an iterator object.</dd> 
<dt>&quot;iterator&quot;</dt> 
<dd>Returns the RDF::Trine::Iterator object after parsing is complete.</dd> 
<dt>&quot;iterator_class&quot;</dt> 
<dd>Returns the iterator class appropriate for the parsed results (either ::Iterator::Boolean or ::Iterator::Bindings).</dd> 
<dt>&quot;iterator_args&quot;</dt> 
<dd>Returns the arguments suitable for passing to the iterator constructor after the iterator data.</dd> 
<dt>&quot;pull_result&quot;</dt> 
<dd>Returns the next result from the iterator, if available (if it has been parsed yet). Otherwise, returns the empty list.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
