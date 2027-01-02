---
title: "HTML::Microformats::Format::hCalendar(3)"
name: "html-microformats-format-hcalendar"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hcalendar/"
description: "HTML::Microformats::Format::hCalendar – the hCalendar microformat"
---

<p>HTML::Microformats::Format::hCalendar – the hCalendar microformat</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hCalendar;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @cals    = HTML::Microformats::Format::hCalendar-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $cal (@cals)
 {
   foreach my $event ($cal-&gt;get_vevent)
   {
     printf("%s: %s\n", $ev-&gt;get_dtstart, $ev-&gt;get_summary);
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hCalendar inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;to_icalendar&quot; <p>This method exports the data in iCalendar format. It requires RDF::iCalendar to work, and will throw an error at run-time if it's not available.</p> </dd>
</dl> <h2>MICROFORMAT</h2>
<p>HTML::Microformats::Format::hCalendar supports hCalendar as described at &lt;http://microformats.org/wiki/User:TobyInk/hcalendar-1.1&gt;.</p> <h2>RDF OUTPUT</h2>
<p>Data is returned using the W3C's revised iCalendar vocabulary (&lt;http://www.w3.org/2002/12/cal/icaltzd#&gt;) with some supplemental terms from Toby Inkster's revised iCalendar extensions vocabulary (&lt;http://buzzword.org.uk/rdf/icaltzdx#&gt;) and occasional other terms.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
