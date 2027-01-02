---
title: "RDF::iCalendar::Exporter(3)"
name: "rdf-icalendar-exporter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-icalendar-exporter/"
description: "RDF::iCalendar::Exporter – export RDF data to iCalendar format"
---

<p>RDF::iCalendar::Exporter – export RDF data to iCalendar format</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::iCalendar;
 
 my $input    = "http://example.com/calendar-data.ics";
 my $exporter = RDF::iCalendar::Exporter-&gt;new;
 
 print $_ foreach $exporter-&gt;export_calendars($input);</code></pre><h2>DESCRIPTION</h2>
<p>This module reads RDF and writes iCalendar files.</p>
<p>This is a subclass of RDF::vCard::Exporter, so it can also export vCards.</p> <h3>Constructor</h3>
<dl> 
<dt>•</dt> 
<dd>new(%options) <p>Returns a new RDF::iCalendar::Exporter object.</p> <p>There are no valid options at the moment - the hash is reserved for future use.</p> </dd>
</dl> <h3>Methods</h3>
<ul> <li>&quot;export_calendars($input, %options)&quot; <p>Returns a list of iCalendars found in the input, in no particular order.</p> <p>The input may be a URI, file name, RDF::Trine::Model or anything else that can be handled by the &quot;rdf_parse&quot; method of RDF::TrineShortcuts.</p> <p>Each item in the list returned is an RDF::iCalendar::Entity, though that class overloads stringification, so you can just treat each item as a string mostly.</p> </li> <li>&quot;export_calendar($input, $subject, %options)&quot; <p>As per &quot;export_calendars&quot; but exports just a single calendar.</p> <p>The subject provided must be an RDF::Trine::Node::Blank or RDF::Trine::Node::Resource of type icaltzd:Vcalendar.</p> </li> <li>&quot;export_component($input, $subject, %options)&quot; <p>Exports a component from a calendar - e.g. a single VEVENT</p> <p>The subject provided must be an RDF::Trine::Node::Blank or RDF::Trine::Node::Resource of type icaltzd:Vevent, icaltzd:Vtodo or similar.</p> </li> <li>&quot;export_cards($input, %options)&quot; <p>See RDF::vCard::Exporter.</p> </li> <li>&quot;export_card($input, $subject, %options)&quot; <p>See RDF::vCard::Exporter.</p> </li>
</ul> <h3>RDF Input</h3>
<p>Input is expected to use the newer of the 2005 revision of the W3C's vCard vocabulary &lt;http://www.w3.org/TR/rdfcal/&gt;. (Note that even though this was revised in 2005, the term URIs include &quot;2002&quot; in them.)</p>
<p>Some extensions from the namespace &lt;http://buzzword.org.uk/rdf/icaltzdx#&gt; are also supported.</p> <h3>iCalendar Output</h3>
<p>The output of this module aims at iCalendar (RFC 2445) compliance. In the face of weird input data though, (e.g. an DTSTART property that is a URI instead of a literal) it can pretty easily descend into exporting junk, non-compliant iCalendars.</p>
<p>The output has barely been tested in any iCalendar-supporting software, so beware.</p> <h2>SEE ALSO</h2>
<p>RDF::iCalendar.</p>
<p>RDF::vCard, HTML::Microformats, RDF::TrineShortcuts.</p>
<p>&lt;http://www.w3.org/TR/rdfcal/&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2013 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
