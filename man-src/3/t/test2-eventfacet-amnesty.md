---
title: "Test2::EventFacet::Amnesty(3)"
name: "test2-eventfacet-amnesty"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-amnesty/"
description: "Test2::EventFacet::Amnesty – Facet for assertion amnesty."
---

<p>Test2::EventFacet::Amnesty – Facet for assertion amnesty.</p> <h2>DESCRIPTION</h2>
<p>This package represents what is expected in units of amnesty.</p> <h2>NOTES</h2>
<p>This facet appears in a list instead of being a single item.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $amnesty-&gt;{details}</dt> 
 
<dt>$string = $amnesty-&gt;<b>details()</b></dt> 
<dd>Human readable explanation of why amnesty was granted. <p>Example: <i>Not implemented yet, will fix</i></p> </dd> 
<dt>$short_string = $amnesty-&gt;{tag}</dt> 
 
<dt>$short_string = $amnesty-&gt;<b>tag()</b></dt> 
<dd>Short string (usually 10 characters or less, not enforced, but may be truncated by renderers) categorizing the amnesty.</dd> 
<dt>$bool = $amnesty-&gt;{inherited}</dt> 
 
<dt>$bool = $amnesty-&gt;<b>inherited()</b></dt> 
<dd>This will be true if the amnesty was granted to a parent event and inherited by this event, which is a child, such as an assertion within a subtest that is marked todo.</dd>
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
