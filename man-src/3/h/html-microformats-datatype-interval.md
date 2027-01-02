---
title: "HTML::Microformats::Datatype::Interval(3)"
name: "html-microformats-datatype-interval"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-interval/"
description: "HTML::Microformats::Datatype::Interval – concrete periods of time"
---

<p>HTML::Microformats::Datatype::Interval – concrete periods of time</p> <h2>SYNOPSIS</h2>
<pre><code> my $interval = HTML::Microformats::Datatype::Interval-&gt;new($span);
 print "$interval\n";</code></pre><h2>DESCRIPTION</h2> <h3>Constructors</h3>
<dl> 
<dt>&quot;$i = HTML::Microformats::Datatype::Interval-&gt;new($span)&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::Interval object. <p>$span is a DateTime::Span object.</p> </dd> 
<dt>&quot;$i = HTML::Microformats::Datatype::Interval-&gt;parse($string, $elem, $context)&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::Interval object. <p>$string is an interval represented in ISO 8601 format, for example: '2010-01-01/P1Y' or '2010-01-01/2011-01-01'. $elem is the XML::LibXML::Element being parsed. $context is the document context.</p> <p>This constructor supports a number of experimental microformat interval patterns. e.g.</p>  <pre> &lt;div class=&quot;interval&quot;&gt;
  &lt;span class=&quot;d&quot;&gt;4&lt;/span&gt; days starting from
  &lt;abbr class=&quot;start&quot; title=&quot;2010-01-01&quot;&gt;2010&lt;/abbr&gt;
 &lt;/div&gt;
    </pre> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$span = $i-&gt;span&quot;</dt> 
<dd>Returns a DateTime::Span object.</dd> 
<dt>&quot;$span = $i-&gt;to_string&quot;</dt> 
<dd>Returns an ISO 8601 formatted string representing the interval.</dd> 
<dt>&quot;$d-&gt;datatype&quot;</dt> 
<dd>Returns an the RDF datatype URI representing the data type of this literal.</dd>
</dl> <h3>Function</h3>
<dl> 
<dt>&quot;compare($a, $b)&quot;</dt> 
<dd>Compares intervals $a and $b. Return values are as per 'cmp' (see perlfunc). <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $a-&gt;compare($b);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats, HTML::Microformats::Datatype, DateTime::Span.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
