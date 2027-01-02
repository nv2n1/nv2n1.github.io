---
title: "HTML::Microformats::Format::hEvent(3)"
name: "html-microformats-format-hevent"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hevent/"
description: "HTML::Microformats::Format::hEvent – an hCalendar event component"
---

<p>HTML::Microformats::Format::hEvent – an hCalendar event component</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hCalendar;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @cals    = HTML::Microformats::Format::hCalendar-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $cal (@cals)
 {
   foreach my $ev ($cal-&gt;get_vevent)
   {
     printf("%s: %s\n", $ev-&gt;get_dtstart, $ev-&gt;get_summary);
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hEvent is a helper module for HTML::Microformats::Format::hCalendar. This class is used to represent event components within calendars. Generally speaking, you want to use HTML::Microformats::Format::hCalendar instead.</p>
<p>HTML::Microformats::Format::hEvent inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;to_icalendar&quot; <p>This method exports the data in iCalendar format. It requires RDF::iCalendar to work, and will throw an error at run-time if it's not available.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format::hCalendar, HTML::Microformats::Format, HTML::Microformats.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
