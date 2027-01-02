---
title: "HTML::Microformats::Format::hProduct(3)"
name: "html-microformats-format-hproduct"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hproduct/"
description: "HTML::Microformats::Format::hProduct – the hProduct microformat"
---

<p>HTML::Microformats::Format::hProduct – the hProduct microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hProduct;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::hProduct-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $p (@objects)
 {
   printf("%s\n", $m-&gt;get_fn);
   if ($p-&gt;get_review)
   {
     foreach my $r ($p-&gt;get_review)
     {
       printf("  - reviewed by %s\n", $r-&gt;get_reviewer-&gt;get_fn);
     }
   }
   else
   {
     print "    (no reviews yet)\n";
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hProduct inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hProduct supports hProduct 0.3 as described at &lt;http://microformats.org/wiki/hProduct&gt;, with the following additions:</p>
<dl> 
<dt>•</dt> 
<dd>'item' propagation. <p>If 'review' and 'listing' objects don't have an 'item' set, then their 'item' property is set to this object.</p> </dd>
</dl> <h2>RDF OUTPUT</h2>
<p>Product data is primarily output using GoodRelations v1 (&lt;http://purl.org/goodrelations/v1#&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
