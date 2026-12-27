---
title: "Test2::EventFacet::Control(3)"
name: "test2-eventfacet-control"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-control/"
description: "Test2::EventFacet::Control – Facet for hub actions and behaviors."
---

<p>Test2::EventFacet::Control – Facet for hub actions and behaviors.</p> <h2>DESCRIPTION</h2>
<p>This facet is used when the event needs to give instructions to the Test2 internals.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $control-&gt;{details}</dt> 
 
<dt>$string = $control-&gt;<b>details()</b></dt> 
<dd>Human readable explanation for the special behavior.</dd> 
<dt>$bool = $control-&gt;{global}</dt> 
 
<dt>$bool = $control-&gt;<b>global()</b></dt> 
<dd>True if the event is global in nature and should be seen by all hubs.</dd> 
<dt>$exit = $control-&gt;{terminate}</dt> 
 
<dt>$exit = $control-&gt;<b>terminate()</b></dt> 
<dd>Defined if the test should immediately exit, the value is the exit code and may be 0.</dd> 
<dt>$bool = $control-&gt;{halt}</dt> 
 
<dt>$bool = $control-&gt;<b>halt()</b></dt> 
<dd>True if all testing should be halted immediately.</dd> 
<dt>$bool = $control-&gt;{has_callback}</dt> 
 
<dt>$bool = $control-&gt;<b>has_callback()</b></dt> 
<dd>True if the callback($hub) method on the event should be called.</dd> 
<dt>$encoding = $control-&gt;{encoding}</dt> 
 
<dt>$encoding = $control-&gt;<b>encoding()</b></dt> 
<dd>This can be used to change the encoding from this event onward.</dd> 
<dt>$phase = $control-&gt;{phase}</dt> 
 
<dt>$phase = $control-&gt;<b>phase()</b></dt> 
<dd>Used to signal that a phase change has occurred. Currently only the perl END phase is signaled.</dd>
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
