---
title: "Biblio::SICI::ItemSegment(3)"
name: "biblio-sici-itemsegment"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-sici-itemsegment/"
description: "Biblio::SICI::ItemSegment – The item segment of a SICI"
---

<p>Biblio::SICI::ItemSegment – The item segment of a SICI</p> <h2>VERSION</h2>
<p>version 0.04</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sici = Biblio::SICI-&gt;new();
  $sici-&gt;item-&gt;issn('2232-7651');</code></pre><h2>DESCRIPTION</h2>
<p><i>Please note:</i> You are expected to not directly instantiate objects of this class!</p>
<p>The item segment of a SICI describes various aspects of the serial item referenced by the SICI. Unlike the contribution segment, which may be empty, the item segment is required!</p> <h2>ATTRIBUTES</h2>
<p>For each attribute, clearer (&quot;clear_&quot;) and predicate (&quot;has_&quot;) methods are provided.</p>
<dl> 
<dt>&quot;issn&quot;</dt> 
<dd>The ISSN of the serial.</dd> 
<dt>&quot;chronology&quot;</dt> 
<dd>Identifies a specific date - usually the cover date - for an item of a serial title. Follows the format &quot;YYYYMMDD&quot; with only the applicable levels being used. For &quot;MM&quot;, in addition to 01 to 12, the values 21 to 24 represent seasons (Spring, Summer, Fall, Winter) and the values 31 to 34 represent the four quarters of a year.</dd> 
<dt>&quot;enumeration&quot;</dt> 
<dd>Describes, which item of the serial is referenced. The most common way of identifying an item is using a combination of volume and issue numbers, which is why there are separate attributes for these kinds of data. <p>Please not that setting a value for &quot;enumeration&quot; means that any value present in the attributes &quot;volume&quot;, &quot;issue&quot; or &quot;supplOrIdx&quot; gets removed!</p> </dd> 
<dt>&quot;volume&quot;</dt> 
<dd>The volume designation of the serial item. <p>Please note that setting a value for this attribute automatically clears the &quot;enumeration&quot; attribute.</p> </dd> 
<dt>&quot;issue&quot;</dt> 
<dd>The issue designation of the serial item. <p>Please note that setting a value for this attribute automatically clears the &quot;enumeration&quot; attribute.</p> </dd> 
<dt>&quot;supplOrIdx&quot;</dt> 
<dd>A one character code to describe if the SICI refers to either a supplement of the described item (represented as '+') or to an index (represented as '*') which is published independently from a regular item. <p>(If you wish to refer to an index within an item please have a look at the &quot;dpi&quot; attribute of the control segment!)</p> <p>Please note that setting a value for this attribute automatically clears the &quot;enumeration&quot; attribute.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>LIST &quot;year&quot;()</dt> 
<dd>Extracts the year info from the &quot;chronology&quot; attribute. Returns &quot;undef&quot; if no chronology has been set. May return either one or two values, depending on the given chronology. E.g.:</dd>
</dl> <ul> <li>if the chronology value is <b>199624/199721</b> (an item published Winter 1996 / Spring 1997) this method will return &quot;(1996, 1997)&quot;</li> <li>if the chronology value is <b>20021201</b> (item published on Dec. 1st, 2002) this method will return &quot;(2002)&quot;</li>
</ul> 
<dl> 
<dt>LIST &quot;month&quot;()</dt> 
<dd>Extracts the month(s) from the chronology. Returns &quot;undef&quot; if no chronology has been set or no month info is available from the chronology. May return either one or two values, depending on the given chronology. Each value may be in the ranges 01 to 12, or 21 to 24, or 31 to 34; with 21 to 24 being the codes for the seasons Spring, Summer, Fall, and Winter and 31 to 34 being the codes for the four quarters of a year (cf. the info on the &quot;chronology&quot; attribute). E.g.:</dd>
</dl> <ul> <li>if the chronology value is <b>199911/12</b> (an item published November / December 1999) this method will return &quot;(11, 12)&quot;</li> <li>if the chronology value is <b>20021201</b> (item published on Dec. 1st, 2002) this method will return &quot;(12)&quot;</li> <li>if the chronology value is <b>200721/22</b> (an item published Spring / Summer 2007) this method will return &quot;(21, 22)&quot;</li>
</ul> 
<dl> 
<dt>LIST &quot;day&quot;()</dt> 
<dd>Extracts the days(s) from the chronology. Returns &quot;undef&quot; if no chronology has been set or no day info is available from the chronology. May return either one or two values, depending on the given chronology. E.g.:</dd>
</dl> <ul> <li>if the chronology value is <b>19991101/02</b> (an item published November 1st / November 2nd 1999) this method will return &quot;(01, 02)&quot; (note the leading zeroes!); day spans are quite unlikely, but not prohibited</li> <li>if the chronology value is <b>20021201</b> (item published on Dec. 1st, 2002) this method will return &quot;(01)&quot;</li>
</ul> 
<dl> 
<dt>STRING &quot;to_string&quot;()</dt> 
<dd>Returns a stringified representation of the data in the item segment.</dd> 
<dt>&quot;reset&quot;()</dt> 
<dd>Resets all attributes to their default values.</dd> 
<dt>BOOL &quot;is_valid&quot;()</dt> 
<dd>Checks if the data for the control segment conforms to the standard.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Biblio::SICI::Role::ValidSegment</p> <h2>AUTHOR</h2>
<p>Heiko Jansen &lt;hjansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Heiko Jansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
