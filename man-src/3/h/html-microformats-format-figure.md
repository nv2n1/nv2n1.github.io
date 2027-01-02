---
title: "HTML::Microformats::Format::figure(3)"
name: "html-microformats-format-figure"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-figure/"
description: "HTML::Microformats::Format::figure – the figure microformat"
---

<p>HTML::Microformats::Format::figure – the figure microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::figure;
 use Scalar::Util qw(blessed);
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::figure-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $fig (@objects)
 {
   printf("&lt;%s&gt; %s\n", $fig-&gt;get_image, $fig-&gt;get_legend-&gt;[0]);
   foreach my $maker ($p-&gt;get_credit)
   {
     if (blessed($maker))
     {
       printf("  - by %s\n", $maker-&gt;get_fn);
     }
     else
     {
       printf("  - by %s\n", $maker);
     }
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::figure inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::figure supports figure as described at &lt;http://microformats.org/wiki/figure&gt;.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using Dublin Core and FOAF.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
