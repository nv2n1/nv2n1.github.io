---
title: "Test2::EventFacet(3)"
name: "test2-eventfacet"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet/"
description: "Test2::EventFacet – Base class for all event facets."
---

<p>Test2::EventFacet – Base class for all event facets.</p> <h2>DESCRIPTION</h2>
<p>Base class for all event facets.</p> <h2>METHODS</h2>
<dl> 
<dt>$key = $facet_class-&gt;<b>facet_key()</b></dt> 
<dd>This will return the key for the facet in the facet data hash.</dd> 
<dt>$bool = $facet_class-&gt;<b>is_list()</b></dt> 
<dd>This will return true if the facet should be in a list instead of a single item.</dd> 
<dt>$clone = $facet-&gt;<b>clone()</b></dt> 
 
<dt>$clone = $facet-&gt;clone(%replace)</dt> 
<dd>This will make a shallow clone of the facet. You may specify fields to override as arguments.</dd>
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
