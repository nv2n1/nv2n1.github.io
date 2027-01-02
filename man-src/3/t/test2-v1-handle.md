---
title: "Test2::V1::Handle(3)"
name: "test2-v1-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-v1-handle/"
description: "Test2::V1::Handle – V1 subclass of Test2::Handle."
---

<p>Test2::V1::Handle – V1 subclass of Test2::Handle.</p> <h2>DESCRIPTION</h2>
<p>The Test2::V1 subclass of the Test2::Handle object. This is what you interact with when you use the T2() function in a test.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V1::Handle;
    my $t2 = Test2::V1::Handle-&gt;new();
    $t2-&gt;ok(1, "Passing test");</code></pre><h2>SUBCLASS OVERRIDES</h2>
<p>The default base class used is Test2::V1::Base.</p> <h2>SEE ALSO</h2>
<p>See Test2::Handle for more information.</p> <h2>SOURCE</h2>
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
