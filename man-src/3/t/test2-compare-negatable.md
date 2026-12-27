---
title: "Test2::Compare::Negatable(3)"
name: "test2-compare-negatable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-negatable/"
description: "Test2::Compare::Negatable – Poor mans 'role' for compare objects that can be negated."
---

<p>Test2::Compare::Negatable – Poor mans 'role' for compare objects that can be negated.</p> <h2>DESCRIPTION</h2>
<p>Using this package inside an Test2::Compare::Base subclass will overload &quot;!$obj&quot; and import clone_negate() and toggle_negate().</p> <h2>WHY?</h2>
<p>Until perl 5.18 the 'fallback' parameter to overload would not be inherited, so we cannot use inheritance for the behavior we actually want. This module works around the problem by emulating the &quot;use overload&quot; call we want for each consumer class.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>$bool = $obj-&gt;negate</dt> 
 
<dt>$obj-&gt;set_negate($bool)</dt> 
 
<dt>$attr = <b>NEGATE()</b></dt> 
<dd>The NEGATE attribute will be added via Test2::Util::HashBase.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$clone = $obj-&gt;<b>clone_negate()</b></dt> 
<dd>Create a shallow copy of the object, and call &quot;toggle_negate&quot; on it.</dd> 
<dt>$obj-&gt;<b>toggle_negate()</b></dt> 
<dd>Toggle the negate attribute. If the attribute was on it will now be off, if it was off it will now be on.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
