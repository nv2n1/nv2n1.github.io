---
title: "Test2::Compare::Array(3)"
name: "test2-compare-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-array/"
description: "Test2::Compare::Array – Internal representation of an array comparison."
---

<p>Test2::Compare::Array – Internal representation of an array comparison.</p> <h2>DESCRIPTION</h2>
<p>This module is an internal representation of an array for comparison purposes.</p> <h2>METHODS</h2>
<dl> 
<dt>$ref = $arr-&gt;<b>inref()</b></dt> 
<dd>If the instance was constructed from an actual array, this will return the reference to that array.</dd> 
<dt>$bool = $arr-&gt;ending</dt> 
 
<dt>$arr-&gt;set_ending($bool)</dt> 
<dd>Set this to true if you would like to fail when the array being validated has more items than the check. That is, if you check indexes 0-3 but the array has values for indexes 0-4, it will fail and list that last item in the array as unexpected. If set to false then it is assumed you do not care about extra items.</dd> 
<dt>$hashref = $arr-&gt;<b>items()</b></dt> 
<dd>Returns the hashref of &quot;key =&gt; val&quot; pairs to be checked in the array.</dd> 
<dt>$arr-&gt;set_items($hashref)</dt> 
<dd>Accepts a hashref to permit indexes to be skipped if desired. <p><b>Note:</b> that there is no validation when using &quot;set_items&quot;, it is better to use the &quot;add_item&quot; interface.</p> </dd> 
<dt>$arrayref = $arr-&gt;<b>order()</b></dt> 
<dd>Returns an arrayref of all indexes that will be checked, in order.</dd> 
<dt>$arr-&gt;set_order($arrayref)</dt> 
<dd>Sets the order in which indexes will be checked. <p><b>Note:</b> that there is no validation when using &quot;set_order&quot;, it is better to use the &quot;add_item&quot; interface.</p> </dd> 
<dt>$name = $arr-&gt;<b>name()</b></dt> 
<dd>Always returns the string &quot;&lt;ARRAY&gt;&quot;.</dd> 
<dt>$bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool)</dt> 
<dd>Check if $got is an array reference or not.</dd> 
<dt>$idx = $arr-&gt;<b>top_index()</b></dt> 
<dd>Returns the topmost index which is checked. This will return undef if there are no items, or 0 if there is only 1 item.</dd> 
<dt>$arr-&gt;add_item($item)</dt> 
<dd>Push an item onto the list of values to be checked.</dd> 
<dt>$arr-&gt;add_item($idx =&gt; $item)</dt> 
<dd>Add an item to the list of values to be checked at the specified index.</dd> 
<dt>$arr-&gt;add_filter(sub { ... })</dt> 
<dd>Add a filter sub. The filter receives all remaining values of the array being checked, and should return the values that should still be checked. The filter will be run between the last item added and the next item added.</dd> 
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
