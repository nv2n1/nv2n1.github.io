---
title: "HTML::Microformats::Format::hReviewAggregate(3)"
name: "html-microformats-format-hreviewaggregate"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hreviewaggregate/"
description: "HTML::Microformats::Format::hReviewAggregate – the hReview-aggregate microformat"
---

<p>HTML::Microformats::Format::hReviewAggregate – the hReview-aggregate microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hReviewAggregate;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @reviews = HTML::Microformats::Format::hReviewAggregate-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $review (@reviews)
 {
   print Dumper($review-&gt;data) . "\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hReviewAggregate inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hReviewAggregate supports hReview-aggregate 0.2 as described at &lt;http://microformats.org/wiki/hreview-aggregate&gt; with the following differences:</p>
<ul> <li>hAudio <p>hAudio microformats can be used as the reviewed item.</p> </li> <li>hReview properties <p>A few properties are supported from (non-aggregate) hReview - e.g. 'bookmark', 'tag', 'description' and 'type'.</p> </li>
</ul> <h2>RDF OUTPUT</h2>
<p>&lt;http://www.purl.org/stuff/rev#&gt;, &lt;http://ontologi.es/hreview#&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats::Format::hReview, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
