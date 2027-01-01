---
title: "Bio::Range(3)"
name: "bio-range"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-range/"
description: "Bio::Range – Pure perl RangeI implementation"
---

<p>Bio::Range – Pure perl RangeI implementation</p> <h2>SYNOPSIS</h2>
<pre><code>  $range = Bio::Range-&gt;new(-start=&gt;10, -end=&gt;30, -strand=&gt;+1);
  $r2 = Bio::Range-&gt;new(-start=&gt;15, -end=&gt;200, -strand=&gt;+1);
  print join(', ', $range-&gt;union($r2)), "\n";
  print join(', ', $range-&gt;intersection($r2)), "\n";
  print $range-&gt;overlaps($r2), "\n";
  print $range-&gt;contains($r2), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This provides a pure perl implementation of the BioPerl range interface.</p>
<p>Ranges are modeled as having (start, end, length, strand). They use Bio-coordinates - all points &gt;= start and &lt;= end are within the range. End is always greater-than or equal-to start, and length is greather than or equal to 1. The behaviour of a range is undefined if ranges with negative numbers or zero are used.</p>
<p>So, in summary:</p>

<pre>  length = end - start + 1
  end &gt;= start
  strand = (-1 | 0 | +1)
</pre> <h2>FEEDBACK</h2> <h3>Mailing Lists</h3>
<p>User feedback is an integral part of the evolution of this and other Bioperl modules. Send your comments and suggestions preferably to one of the Bioperl mailing lists. Your participation is much appreciated.</p>

<pre>  bioperl-l@bioperl.org                  - General discussion
  http://bioperl.org/wiki/Mailing_lists  - About the mailing lists
</pre> <h3>Support</h3>
<p>Please direct usage questions or support issues to the mailing list:</p>
<p><i>bioperl-l@bioperl.org</i></p>
<p>rather than to the module maintainer directly. Many experienced and reponsive experts will be able look at the problem and quickly address it. Please include a thorough description of the problem with code and data examples if at all possible.</p> <h3>Reporting Bugs</h3>
<p>Report bugs to the Bioperl bug tracking system to help us keep track the bugs and their resolution. Bug reports can be submitted via the web:</p>

<pre>  https://github.com/bioperl/bioperl-live/issues
</pre> <h2>AUTHOR - Heikki Lehvaslaiho</h2>
<p>Email heikki-at-bioperl-dot-org</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h2>Constructors</h2> <h3>new</h3>
<pre>  Title   : new
  Usage   : $range = Bio::Range-&gt;new(-start =&gt; 100, -end=&gt; 200, -strand = +1);
  Function: generates a new Bio::Range
  Returns : a new range
  Args    : -strand (defaults to 0) and any two of (-start, -end, -length),
            the third will be calculated
</pre> <h3>unions</h3>
<pre> Title   : unions
 Usage   : @unions = Bio::Range-&gt;unions(@ranges);
 Function: generate a list of non-intersecting Bio::Range objects
           from a list of Bio::Range objects which may intersect
 Returns : a list of Bio::Range objects
 Args    : a list of Bio::Range objects
</pre> <h2>Member variable access</h2>
<p>These methods let you get at and set the member variables</p> <h3>start</h3>
<pre>  Title    : start
  Function : return or set the start co-ordinate
  Example  : $s = $range-&gt;start(); $range-&gt;start(7);
  Returns  : the value of the start co-ordinate
  Args     : optionally, the new start co-ordinate
  Overrides: Bio::RangeI::start
</pre> <h3>end</h3>
<pre>  Title    : end
  Function : return or set the end co-ordinate
  Example  : $e = $range-&gt;end(); $range-&gt;end(2000);
  Returns  : the value of the end co-ordinate
  Args     : optionally, the new end co-ordinate
  Overrides: Bio::RangeI::end
</pre> <h3>strand</h3>
<pre>  Title    : strand
  Function : return or set the strandedness
  Example  : $st = $range-&gt;strand(); $range-&gt;strand(-1);
  Returns  : the value of the strandedness (-1, 0 or 1)
  Args     : optionally, the new strand - (-1, 0, 1) or (-, ., +).
  Overrides: Bio::RangeI::strand
</pre> <h3>length</h3>
<pre>  Title    : length
  Function : returns the length of this range
  Example  : $length = $range-&gt;length();
  Returns  : the length of this range, equal to end - start + 1
  Args     : if you attempt to set the length an exception will be thrown
  Overrides: Bio::RangeI::Length
</pre> <h3>toString</h3>
<pre>  Title   : toString
  Function: stringifies this range
  Example : print $range-&gt;toString(), &quot;\n&quot;;
  Returns : a string representation of this range
</pre> <h2>Boolean Methods</h2>
<p>These methods return true or false.</p>

<pre> $range-&gt;overlaps($otherRange) &amp;&amp; print &quot;Ranges overlap\n&quot;;
</pre> <h3>overlaps</h3>
<pre>  Title    : overlaps
  Usage    : if($r1-&gt;overlaps($r2)) { do stuff }
  Function : tests if $r2 overlaps $r1
  Args     : a range to test for overlap with
  Returns  : true if the ranges overlap, false otherwise
  Inherited: Bio::RangeI
</pre> <h3>contains</h3>
<pre>  Title    : contains
  Usage    : if($r1-&gt;contains($r2) { do stuff }
  Function : tests whether $r1 totally contains $r2
  Args     : a range to test for being contained
  Returns  : true if the argument is totally contained within this range
  Inherited: Bio::RangeI
</pre> <h3>equals</h3>
<pre>  Title    : equals
  Usage    : if($r1-&gt;equals($r2))
  Function : test whether $r1 has the same start, end, length as $r2
  Args     : a range to test for equality
  Returns  : true if they are describing the same range
  Inherited: Bio::RangeI
</pre> <h2>Geometrical methods</h2>
<p>These methods do things to the geometry of ranges, and return triplets (start, end, strand) from which new ranges could be built.</p> <h3>intersection</h3>
<pre>  Title    : intersection
  Usage    : ($start, $stop, $strand) = $r1-&gt;intersection($r2)
  Function : gives the range that is contained by both ranges
  Args     : a range to compare this one to
  Returns  : nothing if they do not overlap, or the range that they do overlap
  Inherited: Bio::RangeI::intersection
</pre> <h3>union</h3>
<pre>  Title    : union
  Usage    : ($start, $stop, $strand) = $r1-&gt;union($r2);
           : ($start, $stop, $strand) = Bio::Range-&gt;union(@ranges);
  Function : finds the minimal range that contains all of the ranges
  Args     : a range or list of ranges
  Returns  : the range containing all of the ranges
  Inherited: Bio::RangeI::union
</pre>
