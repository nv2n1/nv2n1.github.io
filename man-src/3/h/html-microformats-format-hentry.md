---
title: "HTML::Microformats::Format::hEntry(3)"
name: "html-microformats-format-hentry"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-format-hentry/"
description: "HTML::Microformats::Format::hEntry – an hAtom entry"
---

<p>HTML::Microformats::Format::hEntry – an hAtom entry</p> <h2>SYNOPSIS</h2>
<pre><code> use Data::Dumper;
 use HTML::Microformats::DocumentContext;
 use HTML::Microformats::Format::hAtom;
 my $context = HTML::Microformats::DocumentContext-&gt;new($dom, $uri);
 my @feeds   = HTML::Microformats::Format::hAtom-&gt;extract_all(
                   $dom-&gt;documentElement, $context);
 foreach my $feed (@feeds)
 {
   foreach my $entry ($feed-&gt;get_entry)
   {
     print $entry-&gt;get_link . "\n";
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>HTML::Microformats::Format::hEntry is a helper module for HTML::Microformats::Format::hAtom. This class is used to represent entries within feeds. Generally speaking, you want to use HTML::Microformats::Format::hAtom instead.</p>
<p>HTML::Microformats::Format::hEntry inherits from HTML::Microformats::Format. See the base class definition for a description of property getter/setter methods, constructors, etc.</p> <h3>Additional Method</h3>
<ul> <li>&quot;to_atom&quot; <p>This method exports the data as an XML file containing an Atom &lt;entry&gt;. It requires XML::Atom::FromOWL to work, and will throw an error at run-time if it's not available.</p> </li> <li>&quot;to_icalendar&quot; <p>This method exports the data in iCalendar format (as a VJOURNAL). It requires RDF::iCalendar to work, and will throw an error at run-time if it's not available.</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats::Format, HTML::Microformats, HTML::Microformats::Format::hAtom, HTML::Microformats::Format::hNews.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
