---
title: "Test2::EventFacet::Parent(3)"
name: "test2-eventfacet-parent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-parent/"
description: "Test2::EventFacet::Parent – Facet for events contains other events"
---

<p>Test2::EventFacet::Parent – Facet for events contains other events</p> <h2>DESCRIPTION</h2>
<p>This facet is used when an event contains other events, such as a subtest.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $parent-&gt;{details}</dt> 
 
<dt>$string = $parent-&gt;<b>details()</b></dt> 
<dd>Human readable description of the event.</dd> 
<dt>$hid = $parent-&gt;{hid}</dt> 
 
<dt>$hid = $parent-&gt;<b>hid()</b></dt> 
<dd>Hub ID of the hub that is represented in the parent-child relationship.</dd> 
<dt>$arrayref = $parent-&gt;{children}</dt> 
 
<dt>$arrayref = $parent-&gt;<b>children()</b></dt> 
<dd>Arrayref containing the facet-data hashes of events nested under this one. <p><i>To get the actual events you need to get them from the parent event directly</i></p> </dd> 
<dt>$bool = $parent-&gt;{buffered}</dt> 
 
<dt>$bool = $parent-&gt;<b>buffered()</b></dt> 
<dd>True if the subtest is buffered (meaning the formatter has probably not seen them yet).</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
