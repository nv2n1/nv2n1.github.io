---
title: "Test2::EventFacet::About(3)"
name: "test2-eventfacet-about"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-about/"
description: "Test2::EventFacet::About – Facet with event details."
---

<p>Test2::EventFacet::About – Facet with event details.</p> <h2>DESCRIPTION</h2>
<p>This facet has information about the event, such as event package.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $about-&gt;{details}</dt> 
 
<dt>$string = $about-&gt;<b>details()</b></dt> 
<dd>Summary about the event.</dd> 
<dt>$package = $about-&gt;{package}</dt> 
 
<dt>$package = $about-&gt;<b>package()</b></dt> 
<dd>Event package name.</dd> 
<dt>$bool = $about-&gt;{no_display}</dt> 
 
<dt>$bool = $about-&gt;<b>no_display()</b></dt> 
<dd>True if the event should be skipped by formatters.</dd> 
<dt>$uuid = $about-&gt;{uuid}</dt> 
 
<dt>$uuid = $about-&gt;<b>uuid()</b></dt> 
<dd>Will be set to a uuid if uuid tagging was enabled.</dd> 
<dt>$uuid = $about-&gt;{eid}</dt> 
 
<dt>$uuid = $about-&gt;<b>eid()</b></dt> 
<dd>A unique (for the test job) identifier for the event.</dd>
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
