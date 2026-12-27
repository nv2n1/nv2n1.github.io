---
title: "Test2::EventFacet::Plan(3)"
name: "test2-eventfacet-plan"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-plan/"
description: "Test2::EventFacet::Plan – Facet for setting the plan"
---

<p>Test2::EventFacet::Plan – Facet for setting the plan</p> <h2>DESCRIPTION</h2>
<p>Events use this facet when they need to set the plan.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $plan-&gt;{details}</dt> 
 
<dt>$string = $plan-&gt;<b>details()</b></dt> 
<dd>Human readable explanation for the plan being set. This is normally not rendered by most formatters except when the &quot;skip&quot; field is also set.</dd> 
<dt>$positive_int = $plan-&gt;{count}</dt> 
 
<dt>$positive_int = $plan-&gt;<b>count()</b></dt> 
<dd>Set the number of expected assertions. This should usually be set to 0 when &quot;skip&quot; or &quot;none&quot; are also set.</dd> 
<dt>$bool = $plan-&gt;{skip}</dt> 
 
<dt>$bool = $plan-&gt;<b>skip()</b></dt> 
<dd>When true the entire test should be skipped. This is usually paired with an explanation in the &quot;details&quot; field, and a &quot;control&quot; facet that has &quot;terminate&quot; set to 0.</dd> 
<dt>$bool = $plan-&gt;{none}</dt> 
 
<dt>$bool = $plan-&gt;<b>none()</b></dt> 
<dd>This is mainly used by legacy Test::Builder tests which set the plan to &quot;no plan&quot;, a construct that predates the much better done_testing(). <p>If you are using this in non-legacy code you may need to reconsider the course of your life, maybe a hermitage would suite you?</p> </dd>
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
