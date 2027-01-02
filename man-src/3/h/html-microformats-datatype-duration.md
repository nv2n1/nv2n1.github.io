---
title: "HTML::Microformats::Datatype::Duration(3)"
name: "html-microformats-datatype-duration"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-datatype-duration/"
description: "HTML::Microformats::Datatype::Duration – floating periods of time"
---

<p>HTML::Microformats::Datatype::Duration – floating periods of time</p> <h2>SYNOPSIS</h2>
<pre><code> my $duration = HTML::Microformats::Datatype::Duration-&gt;new($d);
 print "$duration\n";</code></pre><h2>DESCRIPTION</h2> <h3>Constructors</h3>
<dl> 
<dt>&quot;$d = HTML::Microformats::Datatype::Duration-&gt;new($duration)&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::Duration object. <p>$duration is a DateTime::Duration object.</p> </dd> 
<dt>&quot;$d = HTML::Microformats::Datatype::Duration-&gt;parse($string, $elem, $context)&quot;</dt> 
<dd>Creates a new HTML::Microformats::Datatype::Duration object. <p>$string is a duration represented in ISO 8601 format, for example: 'P1Y' or 'PT2H29M58.682S'. $elem is the XML::LibXML::Element being parsed. $context is the document context.</p> <p>The standard way of representing durations in Microformats is as an ISO 8601 string:</p>  <pre> &lt;abbr class=&quot;duration&quot; title=&quot;P4DT4H&quot;&gt;4 and a half days&lt;/abbr&gt;
    </pre> <p>This constructor also supports a number of experimental microformat duration patterns. ISO-31 class names are supported:</p>  <pre> &lt;div class=&quot;duration&quot;&gt;
  &lt;span claa=&quot;d&quot;&gt;4&lt;/span&gt; and
  &lt;abbr title=&quot;12&quot; class=&quot;h&quot;&gt;a half&lt;/abbr&gt; days.
 &lt;/div&gt;
    </pre> <p>As are metric/SI measures (in seconds):</p>  <pre> &lt;span class=&quot;duration&quot;&gt;124 s&lt;/span&gt;
 &lt;span class=&quot;duration&quot;&gt;124&lt;/span&gt; seconds
    </pre> <p>Or using an hMeasure microformat with no 'item' property, the 'type' property either absent or a case-insensitive match of 'duration' and a unit property of 's'/'sec'/'seconds', 'min'/'minutes', 'h'/'hours' or 'd'/'days'. For example:</p>  <pre> &lt;span class=&quot;duration hmeasure&quot;&gt;
  &lt;b class=&quot;unit&quot;&gt;Days&lt;/b&gt;: &lt;span class=&quot;num&quot;&gt;4.5&lt;/span&gt;
 &lt;/span&gt;
    </pre> </dd>
</dl> <h3>Public Methods</h3>
<dl> 
<dt>&quot;$d-&gt;duration&quot;</dt> 
<dd>Returns a DateTime::Duration object.</dd> 
<dt>&quot;$d-&gt;to_string&quot;</dt> 
<dd>Returns an ISO 8601 formatted string representing the duration.</dd> 
<dt>&quot;$d-&gt;datatype&quot;</dt> 
<dd>Returns an the RDF datatype URI representing the data type of this literal.</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt>&quot;compare($a, $b)&quot;</dt> 
<dd>Compares durations $a and $b. Return values are as per 'cmp' (see perlfunc). <p>Note that there is not always a consistent answer when comparing durations. 30 days is longer than a month in February, but shorter than a month in January. Durations are compared as if they were applied to the current datetime (i.e. now).</p> <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $a-&gt;compare($b);
    </pre> </dd> 
<dt>&quot;$c = add($a, $b)&quot;</dt> 
<dd>Adds two durations together. <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $c = $a-&gt;add($b);
    </pre> </dd> 
<dt>&quot;$c = subtract($a, $b)&quot;</dt> 
<dd>Subtracts duration $b from $a. <p>This function is not exported by default.</p> <p>Can also be used as a method:</p>  <pre> $c = $a-&gt;subtract($b);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats, HTML::Microformats::Datatype, DateTime::Duration.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
