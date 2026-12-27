---
title: "Test2::Compare::Bag(3)"
name: "test2-compare-bag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-bag/"
description: "Test2::Compare::Bag – Internal representation of a bag comparison."
---

<p>Test2::Compare::Bag – Internal representation of a bag comparison.</p> <h2>DESCRIPTION</h2>
<p>This module is an internal representation of a bag for comparison purposes.</p> <h2>METHODS</h2>
<dl> 
<dt>$bool = $arr-&gt;ending</dt> 
 
<dt>$arr-&gt;set_ending($bool)</dt> 
<dd>Set this to true if you would like to fail when the array being validated has more items than the check. That is, if you check for 4 items but the array has 5 values, it will fail and list that unmatched item in the array as unexpected. If set to false then it is assumed you do not care about extra items.</dd> 
<dt>$arrayref = $arr-&gt;<b>items()</b></dt> 
<dd>Returns the arrayref of values to be checked in the array.</dd> 
<dt>$arr-&gt;set_items($arrayref)</dt> 
<dd>Accepts an arrayref. <p><b>Note:</b> that there is no validation when using &quot;set_items&quot;, it is better to use the &quot;add_item&quot; interface.</p> </dd> 
<dt>$name = $arr-&gt;<b>name()</b></dt> 
<dd>Always returns the string &quot;&lt;BAG&gt;&quot;.</dd> 
<dt>$bool = $arr-&gt;verify(got =&gt; $got, exists =&gt; $bool)</dt> 
<dd>Check if $got is an array reference or not.</dd> 
<dt>$arr-&gt;add_item($item)</dt> 
<dd>Push an item onto the list of values to be checked.</dd> 
<dt>@deltas = $arr-&gt;deltas(got =&gt; $got, convert =&gt; \&amp;convert, seen =&gt; \%seen)</dt> 
<dd>Find the differences between the expected bag values and those in the $got arrayref.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>Copyright 2018 Gianni Ceccarelli &lt;dakkar@thenautilus.net&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
