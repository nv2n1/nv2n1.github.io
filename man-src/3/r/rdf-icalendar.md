---
title: "RDF::iCalendar(3)"
name: "rdf-icalendar"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-icalendar/"
description: "RDF::iCalendar – convert from RDF to iCalendar"
---

<p>RDF::iCalendar – convert from RDF to iCalendar</p> <h2>DESCRIPTION</h2>
<p>This module doesn't do anything itself; it just loads RDF::iCalendar::Exporter for you.</p> <h3>RDF::iCalendar::Exporter</h3>
<p>RDF::iCalendar::Exporter takes some RDF using the W3C's iCalendar vocabulary, and outputs RDF::iCalendar::Entity objects.</p> <h3>RDF::iCalendar::Importer</h3>
<p><b>RDF::vCard::Importer</b> will do the reverse, but doesn't exist yet.</p> <h3>RDF::iCalendar::Entity</h3>
<p>An RDF::iCalendar::Entity objects is an individual iCalendar calendar. It overloads stringification, so just treat it like a string.</p> <h3>RDF::iCalendar::Line</h3>
<p>RDF::iCalendar::Line is internal fu that you probably don't want to touch.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=RDF-iCalendar&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.w3.org/TR/rdfcal/&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p>
<p>RDF::vCard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2013 Toby Inkster</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
