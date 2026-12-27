---
title: "Test2::Compare::Scalar(3)"
name: "test2-compare-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-scalar/"
description: "Test2::Compare::Scalar – Representation of a Scalar Ref in deep comparisons"
---

<p>Test2::Compare::Scalar – Representation of a Scalar Ref in deep comparisons</p> <h2>DESCRIPTION</h2>
<p>This is used in deep comparisons to represent a scalar reference.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $sr = Test2::Compare::Scalar-&gt;new(item =&gt; 'foo');
    is([\'foo'], $sr, "pass");
    is([\'bar'], $sr, "fail, different value");
    is(['foo'],  $sr, "fail, not a ref");</code></pre><h2>SOURCE</h2>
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
