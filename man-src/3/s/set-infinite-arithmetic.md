---
title: "Set::Infinite::Arithmetic(3)"
name: "set-infinite-arithmetic"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-infinite-arithmetic/"
description: "Set::Infinite::Arithmetic – note: if mode = circle, then \"-5\" counts from end (like a Perl negative array index)."
---

<h3>NAME</h3>
<p>Set::Infinite::Arithmetic - Scalar operations used by <b>quantize()</b> and <b>offset()</b></p> <h3>AUTHOR</h3>
<p>Flavio Soibelmann Glock - fglock@pucrs.br</p> <h3>%_MODE hash of subs</h3>
<pre>    $a-&gt;offset ( value =&gt; [1,2], mode =&gt; 'offset', unit =&gt; 'days' );
    $a-&gt;offset ( value =&gt; [1,2, -5,-4], mode =&gt; 'offset', unit =&gt; 'days' );
</pre>
<p>note: if mode = circle, then &quot;-5&quot; counts from end (like a Perl negative array index).</p>

<pre>    $a-&gt;offset ( value =&gt; [1,2], mode =&gt; 'offset', unit =&gt; 'days', strict =&gt; $a );
</pre>
<p>option 'strict' will return intersection($a,offset). Default: none.</p> <h3>%subs_offset2($object, $offset1, $offset2)</h3>
<pre>    &amp;{ $subs_offset2{$unit} } ($object, $offset1, $offset2);
</pre>
<p>A hash of functions that return:</p>

<pre>    ($object+$offset1, $object+$offset2)
</pre>
<p>in $unit context.</p>
<p>Returned $object+$offset1, $object+$offset2 may be scalars or objects.</p> <h3>%Offset_to_value($object, $offset)</h3> <h3>%Init_quantizer($object)</h3>
<pre>    $Offset_to_value{$unit} ($object, $offset);
    $Init_quantizer{$unit} ($object);
</pre>
<p>Maps an 'offset value' to a 'value'</p>
<p>A hash of functions that return ( int($object) + $offset ) in $unit context.</p>
<p>Init_quantizer subroutines must be called before using subs_offset1 functions.</p>
<p>int(object)+offset is a scalar.</p>
<p>Offset_to_value is optimized for calling it multiple times on the same object, with different offsets. That's why there is a separate initialization subroutine.</p>
<p>$self-&gt;{offset} is created on initialization. It is an index used by the memoization cache.</p>
