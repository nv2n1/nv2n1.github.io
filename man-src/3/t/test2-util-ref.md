---
title: "Test2::Util::Ref(3)"
name: "test2-util-ref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-ref/"
description: "Test2::Util::Ref – Tools for inspecting or manipulating references."
---

<p>Test2::Util::Ref – Tools for inspecting or manipulating references.</p> <h2>DESCRIPTION</h2>
<p>These are used by Test2::Tools to inspect, render, or manipulate references.</p> <h2>EXPORTS</h2>
<p>All exports are optional. You must specify subs to import.</p>
<dl> 
<dt>$type = rtype($ref)</dt> 
<dd>A normalization between Scalar::Util::reftype() and ref(). <p>Always returns a string.</p> <p>Returns 'REGEXP' for regex types</p> <p>Returns '' for non-refs</p> <p>Otherwise returns what Scalar::Util::reftype() returns.</p> </dd> 
<dt>$addr_str = render_ref($ref)</dt> 
<dd>Always returns a string. For unblessed references this returns something like &quot;SCALAR(0x...)&quot;. For blessed references it returns &quot;My::Thing=SCALAR(0x...)&quot;. The only difference between this and $add_str = &quot;$thing&quot; is that it ignores any overloading to ensure it is always the ref address.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
