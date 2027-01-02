---
title: "HTML::Microformats::Format::hReview(3)"
name: "html-microformats-format-hreview"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hreview/"
description: "HTML::Microformats::Format::hReview – the hReview and xFolk microformats"
---

<p>HTML::Microformats::Format::hReview – the hReview and xFolk microformats</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hReview;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @reviews = HTML::Microformats::Format::hReview-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $review (@reviews)
 {
   print $review-&gt;get_reviewer-&gt;get_fn . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hReview inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hReview supports hReview 0.3 and xFolk as described at &lt;http://microformats.org/wiki/hreview&gt; and &lt;http://microformats.org/wiki/xfolk&gt;, with the following differences:</p>
<ul> <li>hAudio <p>hAudio microformats can be used as the reviewed item.</p> <p>(At the time of writing this documentation however, HTML::Microformats didn't support hAudio!)</p> </li> <li>Jumbled-up <p>Support for xFolk and hReview are bundled together, so properties are usually supported in both, even if only defined by one microformat spec. (e.g. reviewer is defined by hReview, but this module supports it in xFolk entries.)</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>&lt;http://www.purl.org/stuff/rev#&gt;, &lt;http://ontologi.es/hreview#&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p>
<p>Known limitations:</p>
<dl> 
<dt>•</dt> 
<dd>If no &quot;reviewer&quot; is found inside the hReview, parsers should look outside the hReview, in the context of the page, for the &quot;reviewer&quot;. If there is no &quot;reviewer&quot; outside either, then parsers should use the author defined by the containing document language, e.g. for HTML documents, the &lt;address&gt; contact info for the page (which is ideally marked up as an hCard as well).</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
