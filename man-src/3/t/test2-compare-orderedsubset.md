---
title: "Test2::Compare::OrderedSubset(3)"
name: "test2-compare-orderedsubset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-orderedsubset/"
description: "Test2::Compare::OrderedSubset – Internal representation of an ordered subset."
---

<p>Test2::Compare::OrderedSubset – Internal representation of an ordered subset.</p> <h2>DESCRIPTION</h2>
<p>This module is used to ensure an array has all the expected items int he expected order. It ignores any unexpected items mixed into the array. It only cares that all the expected values are present, and in order, everything else is noise.</p> <h2>METHODS</h2>
<dl> 
<dt>$ref = $arr-&gt;<b>inref()</b></dt> 
<dd>If the instance was constructed from an actual array, this will have the reference to that array.</dd> 
<dt>$arrayref = $arr-&gt;<b>items()</b></dt> 
 
<dt>$arr-&gt;set_items($arrayref)</dt> 
<dd>All the expected items, in order.</dd> 
<dt>$name = $arr-&gt;<b>name()</b></dt> 
<dd>Always returns the string &quot;&lt;ORDERED SUBSET&gt;&quot;.</dd> 
<dt>$bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool)</dt> 
<dd>Check if $got is an array reference or not.</dd> 
<dt>$arr-&gt;add_item($item)</dt> 
<dd>Add an item to the list of values to check.</dd> 
<dt>@deltas = $arr-&gt;deltas(got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dt> 
<dd>Find the differences between the expected array values and those in the $got arrayref.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
