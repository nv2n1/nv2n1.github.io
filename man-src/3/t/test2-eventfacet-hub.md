---
title: "Test2::EventFacet::Hub(3)"
name: "test2-eventfacet-hub"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-hub/"
description: "Test2::EventFacet::Hub – Facet for the hubs an event passes through."
---

<p>Test2::EventFacet::Hub – Facet for the hubs an event passes through.</p> <h2>DESCRIPTION</h2>
<p>These are a record of the hubs an event passes through. Most recent hub is the first one in the list.</p> <h2>FACET FIELDS</h2>
<dl> 
<dt>$string = $trace-&gt;{details}</dt> 
 
<dt>$string = $trace-&gt;<b>details()</b></dt> 
<dd>The hub class or subclass</dd> 
<dt>$int = $trace-&gt;{pid}</dt> 
 
<dt>$int = $trace-&gt;<b>pid()</b></dt> 
<dd>PID of the hub this event was sent to.</dd> 
<dt>$int = $trace-&gt;{tid}</dt> 
 
<dt>$int = $trace-&gt;<b>tid()</b></dt> 
<dd>The thread ID of the hub the event was sent to.</dd> 
<dt>$hid = $trace-&gt;{hid}</dt> 
 
<dt>$hid = $trace-&gt;<b>hid()</b></dt> 
<dd>The ID of the hub that the event was send to.</dd> 
<dt>$huuid = $trace-&gt;{huuid}</dt> 
 
<dt>$huuid = $trace-&gt;<b>huuid()</b></dt> 
<dd>The UUID of the hub that the event was sent to.</dd> 
<dt>$int = $trace-&gt;{nested}</dt> 
 
<dt>$int = $trace-&gt;<b>nested()</b></dt> 
<dd>How deeply nested the hub was.</dd> 
<dt>$bool = $trace-&gt;{buffered}</dt> 
 
<dt>$bool = $trace-&gt;<b>buffered()</b></dt> 
<dd>True if the event was buffered and not sent to the formatter independent of a parent (This should never be set when nested is 0 or &quot;undef&quot;).</dd>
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
