---
title: "Number::Tolerant(3)"
name: "number-tolerant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-tolerant/"
description: "Number::Tolerant – tolerance ranges for inexact numbers"
---

<p>Number::Tolerant – tolerance ranges for inexact numbers</p> <h2>VERSION</h2>
<p>version 1.710</p> <h2>SYNOPSIS</h2>
<pre><code> use Number::Tolerant;
 my $range  = tolerance(10 =&gt; to =&gt; 12);
 my $random = 10 + rand(2);
 die "I shouldn't die" unless $random == $range;
 print "This line will always print.\n";</code></pre><h2>DESCRIPTION</h2>
<p>Number::Tolerant creates a number-like object whose value refers to a range of possible values, each equally acceptable. It overloads comparison operations to reflect this.</p>
<p>I use this module to simplify the comparison of measurement results to specified tolerances.</p>

<pre> reject $product unless $measurement == $specification;
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>Instantiation</h3>
<p><i>new</i></p>
<p><i>tolerance</i></p>
<p>There is a &quot;new&quot; method on the Number::Tolerant class, but it also exports a simple function, &quot;tolerance&quot;, which will return an object of the Number::Tolerant class. Both use the same syntax:</p>

<pre> my $range = Number::Tolerant-&gt;new( $x =&gt; $method =&gt; $y);
 my $range = tolerance( $x =&gt; $method =&gt; $y);
</pre>
<p>The meaning of $x and $y are dependent on the value of $method, which describes the nature of the tolerance. Tolerances can be defined in five ways, at present:</p>

<pre>  method              range
 -------------------+------------------
  plus_or_minus     | x +/- y
  plus_or_minus_pct | x +/- (y% of x)
  or_more           | x to Inf
  or_less           | x to -Inf
  more_than         | x to Inf, not x
  less_than         | x to -Inf, not x
  to                | x to y
  infinite          | -Inf to Inf
  offset            | (x + y1) to (x + y2)
</pre>
<p>For &quot;or_less&quot; and &quot;or_more&quot;, $y is ignored if passed. For &quot;infinite&quot;, neither $x nor $y is used; &quot;infinite&quot; should be the sole argument. The first two arguments can be reversed for &quot;more_than&quot; and &quot;less_than&quot;, to be more English-like.</p>
<p>Offset tolerances are slightly unusual. Here is an example:</p>

<pre>  my $offset_tolerance = tolerance(10 =&gt; offset =&gt; (-3, 5));
  # stringifies to: 10 (-3 +5)
</pre>
<p>An offset is very much like a &quot;plus_or_minus&quot; tolerance, but its center value is not necessarily the midpoint between its extremes. This is significant for comparisons and numifications of the tolerance. Given the following two tolerances:</p>

<pre>  my $pm_dice = tolerance(10.5 =&gt; plus_or_minus =&gt; 7.5);
  my $os_dice = tolerance(11 =&gt; offset =&gt; (-8, 7));
</pre>
<p>The first will sort as numerically less than the second.</p>
<p>If the given arguments can't be formed into a tolerance, an exception will be raised.</p>
<p><i>from_string</i></p>
<p>A new tolerance can be instantiated from the stringification of an old tolerance. For example:</p>

<pre> my $range = Number::Tolerant-&gt;from_string(&quot;10 to 12&quot;);
 die &quot;Everything's OK!&quot; if 11 == $range; # program dies of joy
</pre>
<p>This will <i>not</i> yet parse stringified unions, but that will be implemented in the future. (I just don't need it yet.)</p>
<p>If a string can't be parsed, an exception is raised.</p> <h3>stringify_as</h3>
<pre>  my $string = $tolerance-&gt;stringify_as($type);
</pre>
<p>This method does nothing! Someday, it will stringify the given tolerance as a different type, if possible. &quot;10 +/- 1&quot; will &quot;stringify_as('plus_or_minus_pct')&quot; to &quot;10 +/- 10%&quot; for example.</p> <h3>numify</h3>
<pre>  my $n = $tolerance-&gt;numify;
</pre>
<p>This returns the numeric form of a tolerance. If a tolerance has both a minimum and a maximum, and they are the same, then that is the numification. Otherwise, numify returns undef.</p> <h3>Overloading</h3>
<p>Tolerances overload a few operations, mostly comparisons.</p>
<dl> 
<dt>boolean</dt> 
<dd>Tolerances are always true.</dd> 
<dt>numify</dt> 
<dd>Most tolerances numify to undef; see &quot;numify&quot;.</dd> 
<dt>stringify</dt> 
<dd>A tolerance stringifies to a short description of itself, generally something like &quot;m &lt; x &lt; n&quot;  <pre> infinite  - &quot;any number&quot;
 to        - &quot;m &lt;= x &lt;= n&quot;
 or_more   - &quot;m &lt;= x&quot;
 or_less   - &quot;x &lt;= n&quot;
 more_than - &quot;m &lt; x&quot;
 less_than - &quot;x &lt; n&quot;
 offset    - &quot;x (-y1 +y2)&quot;
 constant  - &quot;x&quot;
 plus_or_minus     - &quot;x +/- y&quot;
 plus_or_minus_pct - &quot;x +/- y%&quot;
    </pre> </dd> 
<dt>equality</dt> 
<dd>A number is equal to a tolerance if it is neither less than nor greater than it. (See below).</dd> 
<dt>smart match</dt> 
<dd>Same as equality.</dd> 
<dt>comparison</dt> 
<dd>A number is greater than a tolerance if it is greater than its maximum value. <p>A number is less than a tolerance if it is less than its minimum value.</p> <p>No number is greater than an &quot;or_more&quot; tolerance or less than an &quot;or_less&quot; tolerance.</p> <p>&quot;...or equal to&quot; comparisons include the min/max values in the permissible range, as common sense suggests.</p> </dd> 
<dt>tolerance intersection</dt> 
<dd>A tolerance &quot;&amp;&quot; a tolerance or number is the intersection of the two ranges. Intersections allow you to quickly narrow down a set of tolerances to the most stringent intersection of values.  <pre> tolerance(5 =&gt; to =&gt; 6) &amp; tolerance(5.5 =&gt; to =&gt; 6.5);
 # this yields: tolerance(5.5 =&gt; to =&gt; 6)
    </pre> <p>If the given values have no intersection, &quot;()&quot; is returned.</p> <p>An intersection with a normal number will yield that number, if it is within the tolerance.</p> </dd> 
<dt>tolerance union</dt> 
<dd>A tolerance &quot;|&quot; a tolerance or number is the union of the two. Unions allow multiple tolerances, whether they intersect or not, to be treated as one. See Number::Tolerant::Union for more information.</dd>
</dl> <h2>EXTENDING</h2>
<p>This feature is slighly experimental, but it's here.</p>
<p>New tolerance types may be written as subclasses of Number::Tolerant::Type, providing the interface described in its documentation. They can then be enabled or disabled with the following methods:</p> <h3>&quot; enable_plugin &quot;</h3>
<pre>  Number::Tolerant-&gt;enable_plugin($class_name);
</pre>
<p>This method enables the named class, so that attempts to create new tolerances will check against this class. Classes are checked against &quot;validate_plugin&quot; before being enabled. An exception is thrown if the class does not appear to provide the Number::Tolerant::Type interface.</p> <h3>&quot; disable_plugin &quot;</h3>
<pre>  Number::Tolerant-&gt;disable_plugin($class_name);
</pre>
<p>This method will disable the named class, so that future attempts to create new tolerances will not check against this class.</p> <h3>&quot; validate_plugin &quot;</h3>
<pre>  Number::Tolerant-&gt;validate_plugin($class_name);
</pre>
<p>This method checks (naively) that the given class provides the interface defined in Number::Tolerant::Type. If it does not, an exception is thrown.</p> <h2>TODO</h2>
<ul> <li>Extend &quot;from_string&quot; to cover unions.</li> <li>Extend &quot;from_string&quot; to include Number::Range-type specifications.</li> <li>Allow translation into forms not originally used:  <pre> my $range    = tolerance(9 =&gt; to =&gt; 17);
 my $range_pm = $range-&gt;convert_to('plus_minus');
 $range-&gt;stringify_as('plus_minus_pct');
    </pre> </li> <li>Create a factory so that you can simultaneously work with two sets of plugins. <p>This one is very near completion. There will now be two classes that should be used: Number::Tolerant::Factory, which produces tolerances, and Number::Tolerant::Tolerance, which is a tolerance. Both will inherit from N::T, for supporting old code, and N::T will dispatch construction methods to a default factory.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>The module Number::Range provides another way to deal with ranges of numbers. The major differences are: N::R is set-like, not range-like; N::R does not overload any operators. Number::Tolerant will not (like N::R) attempt to parse a textual range specification like &quot;1..2,5,7..10&quot; unless specifically instructed to. (The valid formats for strings passed to &quot;from_string&quot; does not match Number::Range exactly. See TODO.)</p>
<p>The &quot;Number::Range&quot; code:</p>

<pre> $range = Number::Range-&gt;new(&quot;10..15&quot;,&quot;20..25&quot;);
</pre>
<p>Is equivalent to the &quot;Number::Tolerant&quot; code:</p>

<pre> $range = Number::Tolerant::Union-&gt;new(10..15,20..25);
</pre>
<p>...while the following code expresses an actual range:</p>

<pre> $range = tolerance(10 =&gt; to =&gt; 15) | tolerance(20 =&gt; to =&gt; 25);
</pre> <h2>THANKS</h2>
<p>Thanks to Yuval Kogman and #perl-qa for helping find the bizarre bug that drove the minimum required perl up to 5.8</p>
<p>Thanks to Tom Freedman, who reminded me that this code was fun to work on, and also provided the initial implementation for the offset type.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alexandre Mestiashvili &lt;alex@biotec.tu-dresden.de&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Michael Carman &lt;mjcarman@cpan.org&gt;</li> <li>Ricardo SIGNES &lt;rjbs@codesimply.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Smylers &lt;Smylers@stripey.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
