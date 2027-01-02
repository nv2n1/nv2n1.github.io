---
title: "HTML::Microformats::Datatype::RecurringDateTime(3)"
name: "html-microformats-datatype-recurringdatetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-recurringdatetime/"
description: "HTML::Microformats::Datatype::RecurringDateTime – a datetime that recurs"
---

<p>HTML::Microformats::Datatype::RecurringDateTime – a datetime that recurs</p> <h2>SYNOPSIS</h2>
<pre><code> my $r_datetime = HTML::Microformats::Datatype::RecurringDateTime-&gt;new($ical_string);
 print "$r_datetime\n";</code></pre><h2>DESCRIPTION</h2> <h3>Constructors</h3>
<dl> 
<dt>&quot;$r = HTML::Microformats::Datatype::RecurringDateTime-&gt;new($string, [$context])&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::RecurringDateTime object. <p>$string is an iCalendar-RRULE-style string.</p> </dd> 
<dt>&quot;$r = HTML::Microformats::Datatype::RecurringDateTime-&gt;parse($string, $elem, $context)&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::RecurringDateTime object. <p>$string is perhaps an iCalendar-RRULE-style string. $elem is the XML::LibXML::Element being parsed. $context is the document context.</p> <p>This constructor supports a number of experimental microformat interval patterns. e.g.</p>  <pre> &lt;span class=&quot;rrule&quot;&gt;
    The summer lectures are held held &lt;span class=&quot;freq&quot;&gt;yearly&lt;/span&gt;,
    every &lt;span class=&quot;interval&quot;&gt;2&lt;/span&gt;nd year (1999, 2001, etc),
    every &lt;span class=&quot;byday&quot;&gt;Sunday&lt;/span&gt;
    in January &lt;abbr class=&quot;bymonth&quot; title=&quot;1&quot; style=&quot;display:none&quot;&gt;&lt;/abbr&gt;
    at &lt;span class=&quot;byhour&quot;&gt;8&lt;/span&gt;:&lt;span class=&quot;byminute&quot;&gt;30&lt;/span&gt; and
    repeated at &lt;span class=&quot;byhour&quot;&gt;9&lt;/span&gt;:30.
 &lt;/span&gt;
    </pre> </dd> 
<dt>&quot;$r = HTML::Microformats::Datatype::RecurringDateTime-&gt;parse_string($string, [$context])&quot;</dt> 
<dd>Essentially just an alias for &quot;new&quot;.</dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$r-&gt;to_string&quot;</dt> 
<dd>Returns an iCal-RRULE-style formatted string representing the recurrance.</dd> 
<dt>&quot;$r-&gt;datatype&quot;</dt> 
<dd>Returns an the RDF datatype URI representing the data type of this literal.</dd> 
<dt>&quot;$r-&gt;add_to_model($model)&quot;</dt> 
<dd>Adds the recurring datetime to an RDF model as a resource (not a literal).</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats, HTML::Microformats::Datatype.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
