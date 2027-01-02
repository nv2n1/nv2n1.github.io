---
title: "Web::ID::Util(3)"
name: "web-id-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-util/"
description: "Web::ID::Util – utility functions used in Web-ID"
---

<p>Web::ID::Util – utility functions used in Web-ID</p> <h2>DESCRIPTION</h2>
<p>These are utility functions which I found useful building Web-ID. Many of them may also be useful creating the kind of apps that Web-ID is used to authenticate for.</p>
<p>Here is a very brief summary. By <b>default</b>, they're <b>all</b> exported to your namespace. (This module uses Exporter::Tiny so you get pretty good control over what gets exported.)</p>
<dl> 
<dt>&quot;true&quot; - constant for true</dt> 
 
<dt>&quot;false&quot; - constant for false</dt> 
 
<dt>&quot;read_only&quot; - constant for string 'ro' (nice for Moose/Mouse)</dt> 
 
<dt>&quot;read_write&quot; - constant for string 'rw' (nice for Moose/Mouse)</dt> 
 
<dt>get_trine_model($url) - fetches a URL and parses RDF into an RDF::Trine::Model</dt> 
 
<dt>u($curie) - expands a CURIE, returning an RDF::Trine::Node::Resource</dt> 
 
<dt>uu($curie) - as per u($curie), but returns string</dt> 
 
<dt>u() - called with no CURIE, returns the RDF::Trine::NamespaceMap used to map CURIEs to URIs</dt> 
 
<dt>&quot;make_bigint_from_node($node, %options)&quot; - makes a Math::BigInt object from a numeric RDF::Trine::Node::Literal. Supports most datatypes you'd care about, including hexadecimally ones.</dt> 
<dd>Supported options are &quot;fallback&quot; which provides a fallback node which will be used when $node is non-literal; and &quot;fallback_type&quot; either 'dec' or 'hex' which is used when parsing the fallback node, or if $node is a plain literal. (The actual datatype of the fallback node is ignored for hysterical raisins.)</dd>
</dl>
<p>Additionally, any function from List::MoreUtils can be exported by request, except &quot;true&quot; and &quot;false&quot; as they conflict with the constants above.</p>

<pre>  use Web::ID::Utils qw(:default uniq);
</pre> <h2>BUGS</h2>
<p>I don't wanna hear about them unless they cause knock-on bugs for Web::ID itself.</p> <h2>SEE ALSO</h2>
<p>Exporter::Tiny, Web::ID, Acme::24.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
