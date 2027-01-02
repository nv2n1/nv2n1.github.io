---
title: "HTML::Microformats::Format::hNews(3)"
name: "html-microformats-format-hnews"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hnews/"
description: "HTML::Microformats::Format::hNews – the hNews microformat"
---

<p>HTML::Microformats::Format::hNews – the hNews microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hNews;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::hNews-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $article (@objects)
 {
   printf("%s %s\n", $article-&gt;get_link, $article-&gt;get_dateline);
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hNews inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hNews supports hNews as described at &lt;http://microformats.org/wiki/hNews&gt;.</p> <h2>RDF OUTPUT</h2>
<p>hNews is an extension of hAtom; data is returned using the same vocabularies as hAtom, with additional news-specific terms from &lt;http://ontologi.es/hnews#&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hAtom, HTML::Microformats::Format::hEntry.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
