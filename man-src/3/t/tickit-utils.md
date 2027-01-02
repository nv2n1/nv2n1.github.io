---
title: "Tickit::Utils(3)"
name: "tickit-utils"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-utils/"
description: "\"Tickit::Utils\" – utility functions for \"Tickit\""
---

<p>&quot;Tickit::Utils&quot; – utility functions for &quot;Tickit&quot;</p> <h2>DESCRIPTION</h2>
<p>This module provides a number of utility functions used across &quot;Tickit&quot;.</p> <h2>FUNCTIONS</h2> <h3>string_count</h3>
<pre>   $bytes = string_count( $str, $pos, $limit )
</pre>
<p>Given a string in $str and a Tickit::StringPos instance in $pos, updates the counters in $pos by counting the string, and returns the number of bytes consumed. If $limit is given, then it will count no further than any of the limits given.</p> <h3>string_countmore</h3>
<pre>   $bytes = string_countmore( $str, $pos, $limit )
</pre>
<p>Similar to &quot;string_count&quot; but will not zero the counters before it begins. Counters in $pos will still be incremented.</p> <h3>textwidth</h3>
<pre>   $cols = textwidth( $str )
</pre>
<p>Returns the number of screen columns consumed by the given (Unicode) string.</p> <h3>chars2cols</h3>
<pre>   @cols = chars2cols( $text, @chars )
</pre>
<p>Given a list of increasing character positions, returns a list of column widths of those characters. In scalar context returns the first columns width.</p> <h3>cols2chars</h3>
<pre>   @chars = cols2chars( $text, @cols )
</pre>
<p>Given a list of increasing column widths, returns a list of character positions at those widths. In scalar context returns the first character position.</p> <h3>substrwidth</h3>
<pre>   $substr = substrwidth $text, $startcol
   $substr = substrwidth $text, $startcol, $widthcols
   $substr = substrwidth $text, $startcol, $widthcols, $replacement
</pre>
<p>Similar to &quot;substr&quot;, but counts start offset and length in screen columns instead of characters</p> <h3>align</h3>
<pre>   ( $before, $alloc, $after ) = align( $value, $total, $alignment )
</pre>
<p>Returns a list of three integers created by aligning the $value to a position within the $total according to $alignment. The sum of the three returned values will always add to total.</p>
<p>If the value is not larger than the total then the returned allocation will be the entire value, and the remaining space will be divided between before and after according to the given fractional alignment, with more of the remainder being allocated to the $after position in proportion to the alignment.</p>
<p>If the value is larger than the total, then the total is returned as the allocation and the before and after positions will both be given zero.</p> <h3>bound</h3>
<pre>   $val = bound( $min, $val, $max )
</pre>
<p>Returns the value of $val bounded by the given minimum and maximum. Either limit may be left undefined, causing no limit of that kind to be applied.</p> <h3>distribute</h3>
<pre>   distribute( $total, @buckets )
</pre>
<p>Given a total amount of quota, and a list of buckets, distributes the quota among the buckets according to the values given in them.</p>
<p>Each value in the @buckets list is a &quot;HASH&quot; reference which will be modified by the function. On entry, the following keys are inspected.</p>
<dl> 
<dt>base =&gt; INT</dt> 
<dd>If present, this bucket shall be a flexible bucket containing initially this quantity of quota, but may be allocated more, or less, depending on the value of the &quot;expand&quot; key, and how much spare is remaining.</dd> 
<dt>expand =&gt; INT</dt> 
<dd>For a &quot;base&quot; flexible bucket, the relative distribution of &quot;expand&quot; value among the flexible buckets determines how the spare quota is distributed among them. If absent, defaults to 0.</dd> 
<dt>fixed =&gt; INT</dt> 
<dd>If present, this bucket shall be of the exact fixed size given.</dd>
</dl>
<p>On return, the bucket hashes will be modified to contain two more keys:</p>
<dl> 
<dt>value =&gt; INT</dt> 
<dd>The amount of quota allocated to this bucket. For &quot;fixed&quot; buckets, this will be the fixed value. For &quot;base&quot; buckets, this may include extra spare quota distributed in proportion to the &quot;expand&quot; value, or may be reduced in order to fit the total.</dd> 
<dt>start =&gt; INT</dt> 
<dd>Gives the cumulative amount of quota allocated to each previous bucket. The first bucket's &quot;start&quot; value will be 0, the second will be the &quot;value&quot; allocated to the first, and so on.</dd>
</dl>
<p>The bucket hashes will not otherwise be modified; the caller may place any extra keys in the hashes as required.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
