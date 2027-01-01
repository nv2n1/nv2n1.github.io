---
title: "PDL::BadValues(3)"
name: "pdl-badvalues"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-badvalues/"
description: "PDL::BadValues – Discussion of bad value support in PDL"
---

<p>PDL::BadValues – Discussion of bad value support in PDL</p> <h2>DESCRIPTION</h2> <h3>What are bad values and why should I bother with them?</h3>
<p>Sometimes it's useful to be able to specify a certain value is 'bad' or 'missing'; for example CCDs used in astronomy produce 2D images which are not perfect since certain areas contain invalid data due to imperfections in the detector. Whilst PDL's powerful index routines and all the complicated business with dataflow, slices, etc etc mean that these regions can be ignored in processing, it's awkward to do. It would be much easier to be able to say &quot;$c = $x + $y&quot; and leave all the hassle to the computer.</p>
<p>If you're not interested in this, then you may (rightly) be concerned with how this affects the speed of PDL, since the overhead of checking for a bad value at each operation can be large. Because of this, the code has been written to be as fast as possible - particularly when operating on ndarrays which do not contain bad values. In fact, you should notice essentially no speed difference when working with ndarrays which do not contain bad values.</p>
<p>You may also ask 'well, my computer supports IEEE NaN, so I already have this'. They are different things; a bad value signifies &quot;leave this out of processing&quot;, whereas NaN is the result of a mathematically-invalid operation.</p>
<p>Many routines, such as &quot;y=sin(x)&quot;, will propagate NaN's without the user having to code differently, but routines such as &quot;qsort&quot;, or finding the median of an array, need to be re-coded to handle bad values. For floating-point datatypes, &quot;NaN&quot; and &quot;Inf&quot; can be used to flag bad values, but by default special values are used (Default bad values).</p>
<p>There is one default bad value for each datatype, but as of PDL 2.040, you can have different bad values for separate ndarrays of the same type.</p>
<p>You can use &quot;NaN&quot; as the bad value for any floating-point type, including complex.</p> <h3>A quick overview</h3>
<pre> pdl&gt; $x = sequence(4,3);
 pdl&gt; p $x
 [
  [ 0  1  2  3]
  [ 4  5  6  7]
  [ 8  9 10 11]
 ]
 pdl&gt; $x = $x-&gt;setbadif( $x % 3 == 2 )
 pdl&gt; p $x
 [
  [  0   1 BAD   3]
  [  4 BAD   6   7]
  [BAD   9  10 BAD]
 ]
 pdl&gt; $x *= 3
 pdl&gt; p $x
 [
  [  0   3 BAD   9]
  [ 12 BAD  18  21]
  [BAD  27  30 BAD]
 ]
 pdl&gt; p $x-&gt;sum
 120
</pre>
<p>&quot;demo bad&quot; within perldl gives a demonstration of some of the things possible with bad values. These are also available on PDL's web-site, at <i>http://pdl.perl.org/demos/</i>. See PDL::Bad for useful routines for working with bad values and <i>t/bad.t</i> to see them in action.</p>
<p>To find out if a routine supports bad values, use the &quot;badinfo&quot; command in perldl or the &quot;-b&quot; option to pdldoc.</p>
<p>Each ndarray contains a flag - accessible via &quot;$pdl-&gt;badflag&quot; - to say whether there's any bad data present:</p>
<ul> <li>If <b>false/0</b>, which means there's no bad data here, the code supplied by the &quot;Code&quot; option to pp_def() is executed.</li> <li>If <b>true/1</b>, then this says there <i>MAY</i> be bad data in the ndarray, so use the code in the &quot;BadCode&quot; option (assuming that the pp_def() for this routine has been updated to have a BadCode key). You get all the advantages of broadcasting, as with the &quot;Code&quot; option, but it will run slower since you are going to have to handle the presence of bad values.</li>
</ul>
<p>If you create an ndarray, it will have its bad-value flag set to 0. To change this, use &quot;$pdl-&gt;badflag($new_bad_status)&quot;, where $new_bad_status can be 0 or 1. When a routine creates an ndarray, its bad-value flag will depend on the input ndarrays: the bad-value flag will be set true if any of the input ndarrays have the bad-value flag. To check that an ndarray really contains bad data, use the &quot;check_badflag&quot; method.</p>
<p><i>NOTE</i>: propagation of the badflag</p>
<p>If you change the badflag of an ndarray, this change is propagated to all the <i>children</i> of an ndarray, so</p>

<pre>   pdl&gt; $x = zeroes(20,30);
   pdl&gt; $y = $x-&gt;slice('0:10,0:10');
   pdl&gt; $c = $y-&gt;slice(',(2)');
   pdl&gt; print &quot;&gt;&gt;c: &quot;, $c-&gt;badflag, &quot;\n&quot;;
   &gt;&gt;c: 0
   pdl&gt; $x-&gt;badflag(1);
   pdl&gt; print &quot;&gt;&gt;c: &quot;, $c-&gt;badflag, &quot;\n&quot;;
   &gt;&gt;c: 1
</pre>
<p>This is also propagated to the parents of an ndarray, so</p>

<pre>   pdl&gt; print &quot;&gt;&gt;a: &quot;, $x-&gt;badflag, &quot;\n&quot;;
   &gt;&gt;a: 1
   pdl&gt; $c-&gt;badflag(0);
   pdl&gt; print &quot;&gt;&gt;a: &quot;, $x-&gt;badflag, &quot;\n&quot;;
   &gt;&gt;a: 0
</pre>
<p>There's also the issue of what happens if you change the badvalue of an ndarray - should these propagate to children/parents (yes) or whether you should only be able to change the badvalue at the 'top' level - i.e. those ndarrays which do not have parents.</p>
<p>The orig_badvalue() method returns the compile-time value for a given datatype. It works on ndarrays, PDL::Type objects, and numbers - eg</p>

<pre>  $pdl-&gt;orig_badvalue(), byte-&gt;orig_badvalue(), and orig_badvalue(4).
</pre>
<p>To get the current bad value, use the badvalue() method - it has the same syntax as orig_badvalue().</p>
<p>To change the current bad value, supply the new number to badvalue - eg</p>

<pre>  $pdl-&gt;badvalue(2.3), byte-&gt;badvalue(2), badvalue(5,-3e34).
</pre>
<p><i>Note</i>: the value is silently converted to the correct C type, and returned - i.e. &quot;byte-&gt;badvalue(-26)&quot; returns 230 on my Linux machine.</p>
<p>Note that changes to the bad value are <i>NOT</i> propagated to previously-created ndarrays - they will still have the bad flag set, but suddenly the elements that were bad will become 'good', but containing the old bad value. See discussion below.</p> <h3>Bad values and boolean operators</h3>
<p>For those boolean operators in PDL::Ops, evaluation on a bad value returns the bad value. This:</p>

<pre> $mask = $img &gt; $thresh;
</pre>
<p>correctly propagates bad values. This will omit any bad values, but return a bad value if there are no good ones:</p>

<pre> $bool = any( $img &gt; $thresh );
</pre>
<p>As of 2.077, a bad value used as a boolean will throw an exception.</p>
<p>When using one of the 'projection' functions in PDL::Ufunc - such as orover - bad values are skipped over (see the documentation of these functions for the current handling of the case when all elements are bad).</p> <h2>IMPLEMENTATION DETAILS</h2>
<p>A new flag has been added to the state of an ndarray - &quot;PDL_BADVAL&quot;. If unset, then the ndarray does not contain bad values, and so all the support code can be ignored. If set, it does not guarantee that bad values are present, just that they should be checked for.</p>
<p>The &quot;pdl_trans&quot; structure has been extended to include an integer value, &quot;bvalflag&quot;, which acts as a switch to tell the code whether to handle bad values or not. This value is set if any of the input ndarrays have their &quot;PDL_BADVAL&quot; flag set (although this code can be replaced by setting &quot;FindBadStateCode&quot; in pp_def).</p>
<p>The per-ndarray badvalue is a &quot;PDL_Anyval&quot;, a struct with an integer-valued type (like an ndarray), and a union-value that can hold one of any value that PDL can handle. As of 2.086, this value must always have the same type as the ndarray, and this is enforced in the PDL core.</p> <h3>Default bad values</h3>
<p>The default bad values are now stored in a structure within the Core PDL structure - &quot;PDL.bvals&quot; (eg <i>lib/PDL/Core/pdlcore.h</i>); see also &quot;typedef pdl_badvals&quot; in <i>lib/PDL/Core/pdl.h.PL</i> and the BOOT code of <i>lib/PDL/Core.xs</i> where the values are initialised to (hopefully) sensible values. See &quot;badvalue&quot; in PDL::Bad and &quot;orig_badvalue&quot; in PDL::Bad for read/write routines to the values.</p>
<p>The default/original bad values are set to the C type's maximum (unsigned integers) or the minimum (floating-point and signed integers).</p> <h3>How do I change a routine to handle bad values?</h3>
<p>See &quot;BadCode&quot; in PDL::PP and &quot;HandleBad&quot; in PDL::PP.</p>
<p>If you have a routine that you want to be able to use as in-place, look at the routines in <i>bad.pd</i> (or <i>ops.pd</i>) which use the &quot;in-place&quot; option to see how the bad flag is propagated to children using the &quot;xxxBadStatusCode&quot; options. I decided not to automate this as rules would be a little complex, since not every in-place op will need to propagate the badflag (eg unary functions).</p>
<p>This all means that you can change (as of 2.073)</p>

<pre>   Code =&gt; '$a() = $b() + $c();'
</pre>
<p>to</p>

<pre>   Code =&gt; 'PDL_IF_BAD(if ( $ISBAD(b()) || $ISBAD(c()) ) {
                 $SETBAD(a());
               } else,) {
                 $a() = $b() + $c();
               }'
</pre>
<p>which means you only need to maintain the logic in one place, rather than having a separate &quot;BadCode&quot;. &quot;PDL_IF_BAD&quot; evaluates to its first argument if the &quot;badvalue&quot; flag is true, or its second if not. PDL::PP::PDLCode will then create code something like</p>

<pre>   if ( __trans-&gt;bvalflag ) {
        broadcastloop over Code with PDL_IF_BAD set appropriately
   } else {
        broadcastloop over Code with PDL_IF_BAD set appropriately
   }
</pre> <h2>WHAT ABOUT DOCUMENTATION?</h2>
<p>One of the strengths of PDL is its on-line documentation. The aim is to use this system to provide information on how/if a routine supports bad values: in many cases pp_def() contains all the information anyway, so the function-writer doesn't need to do anything at all! For the cases when this is not sufficient, there's the &quot;BadDoc&quot; option. For code written at the Perl level - i.e. in a .pm file - use the &quot;=for bad&quot; pod directive.</p>
<p>This information will be available via man/pod2man/html documentation. It's also accessible from the &quot;perldl&quot; shell - using the &quot;badinfo&quot; command - and the &quot;pdldoc&quot; shell command - using the &quot;-b&quot; option.</p> <h2>AUTHOR</h2>
<p>Copyright (C) Doug Burke (djburke@cpan.org), 2000, 2006.</p>
<p>The per-ndarray bad value support is by Heiko Klein (2006).</p>
