---
title: "Test2::EventFacet::Assert(3)"
name: "test2-eventfacet-assert"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-eventfacet-assert/"
description: "Test2::EventFacet::Assert – Facet representing an assertion."
---

<p>Test2::EventFacet::Assert – Facet representing an assertion.</p> <h2>DESCRIPTION</h2>
<p>The assertion facet is provided by any event representing an assertion that was made.</p> <h2>FIELDS</h2>
<dl> 
<dt>$string = $assert-&gt;{details}</dt> 
 
<dt>$string = $assert-&gt;<b>details()</b></dt> 
<dd>Human readable description of the assertion.</dd> 
<dt>$bool = $assert-&gt;{pass}</dt> 
 
<dt>$bool = $assert-&gt;<b>pass()</b></dt> 
<dd>True if the assertion passed.</dd> 
<dt>$bool = $assert-&gt;{no_debug}</dt> 
 
<dt>$bool = $assert-&gt;<b>no_debug()</b></dt> 
<dd>Set this to true if you have provided custom diagnostics and do not want the defaults to be displayed.</dd> 
<dt>$int = $assert-&gt;{number}</dt> 
 
<dt>$int = $assert-&gt;<b>number()</b></dt> 
<dd>(Optional) assertion number. This may be omitted or ignored. This is usually only useful when parsing/processing TAP. <p><b>Note</b>: This is not set by the Test2 system, assertion number is not known until AFTER the assertion has been processed. This attribute is part of the spec only for harnesses.</p> </dd>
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
