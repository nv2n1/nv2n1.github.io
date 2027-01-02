---
title: "HTML::Microformats::Format::hListing(3)"
name: "html-microformats-format-hlisting"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hlisting/"
description: "HTML::Microformats::Format::hListing – the hListing microformat"
---

<p>HTML::Microformats::Format::hListing – the hListing microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hListing;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @objects = HTML::Microformats::Format::hListing-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $x (@objects)
 {
   printf("%s &lt;%s&gt;\n", $x-&gt;get_summary, $x-&gt;get_permalink);
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hListing inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hListing supports hListing 0.0 as described at &lt;http://microformats.org/wiki/hListing&gt;, with the following additions:</p>
<dl> 
<dt>•</dt> 
<dd>Supports partial datetimes for 'dtexpired'. <p>If, say, only a time is provided, the date and timezone are filled in from 'dtlisted'. This is similar to the behaviour of 'dtstart' and 'dtend' in hCalendar.</p> </dd>
</dl> <h2>RDF OUTPUT</h2>
<p>Listing data is primarily output using GoodRelations v1 (&lt;http://purl.org/goodrelations/v1#&gt;).</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
