---
title: "HTML::Microformats::Format::RelEnclosure(3)"
name: "html-microformats-format-relenclosure"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-relenclosure/"
description: "HTML::Microformats::Format::RelEnclosure – the rel-enclosure microformat"
---

<p>HTML::Microformats::Format::RelEnclosure – the rel-enclosure microformat</p> <h2>SYNOPSIS</h2>
<pre><code> my @enclosures = HTML::Microformats::Format::RelEnclosure-&gt;extract_all(
                   $doc-&gt;documentElement, $context);
 foreach my $e (@enclosures)
 {
   my $type = $l-&gt;get_type || 'unknown';
   printf("%s (%s)\n"), $l-&gt;get_href, $type);
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::RelEnclosure inherits from HTML::Microformats::Format_Rel. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<dl> 
<dt>&quot;$relenc-&gt;get_type()&quot;</dt> 
<dd>Returns the media type (Content-Type) of the resource being linked to. This is taken from the HTML 'type' attribute, so if that's not present, returns undef.</dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::RelEnclosure supports rel-enclosure as described at &lt;http://microformats.org/wiki/rel-enclosure&gt;.</p>
<p>The &quot;title&quot; attribute on the link, and the linked text are taken to be significant.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the RSS Enclosures vocabulary (&lt;http://purl.oclc.org/net/rss_2.0/enc#&gt;) and occasional other terms.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format_Rel, HTML::Microformats, HTML::Microformats::Format::hAtom.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
