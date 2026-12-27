---
title: "Test2::EventFacet::Render(3)"
name: "test2-eventfacet-render"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-render/"
description: "Test2::EventFacet::Render – Facet that dictates how to render an event."
---

<p>Test2::EventFacet::Render – Facet that dictates how to render an event.</p> <h2>DESCRIPTION</h2>
<p>This facet is used to dictate how the event should be rendered by the standard test2 rendering tools. If this facet is present then ONLY what is specified by it will be rendered. It is assumed that anything important or note-worthy will be present here, no other facets will be considered for rendering/display.</p>
<p>This facet is a list type, you can add as many items as needed.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $render-&gt;[#]-&gt;{details}</dt> 
 
<dt>$string = $render-&gt;[#]-&gt;<b>details()</b></dt> 
<dd>Human readable text for display.</dd> 
<dt>$string = $render-&gt;[#]-&gt;{tag}</dt> 
 
<dt>$string = $render-&gt;[#]-&gt;<b>tag()</b></dt> 
<dd>Tag that should prefix/identify the main text.</dd> 
<dt>$string = $render-&gt;[#]-&gt;{facet}</dt> 
 
<dt>$string = $render-&gt;[#]-&gt;<b>facet()</b></dt> 
<dd>Optional, if the display text was generated from another facet this should state what facet it was.</dd> 
<dt>$mode = $render-&gt;[#]-&gt;{mode}</dt> 
 
<dt>$mode = $render-&gt;[#]-&gt;<b>mode()</b></dt> 

</dl> <dl> 
<dt>calculated</dt> 
<dd>Calculated means the facet was generated from another facet. Calculated facets may be cleared and regenerated whenever the event state changes.</dd> 
<dt>replace</dt> 
<dd>Replace means the facet is intended to replace the normal rendering of the event.</dd>
</dl>  <h2>SOURCE</h2>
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
