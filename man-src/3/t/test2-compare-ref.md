---
title: "Test2::Compare::Ref(3)"
name: "test2-compare-ref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-ref/"
description: "Test2::Compare::Ref – Ref comparison"
---

<p>Test2::Compare::Ref – Ref comparison</p> <h2>DESCRIPTION</h2>
<p>Used to compare two refs in a deep comparison.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ref = {};
    my $check = Test2::Compare::Ref-&gt;new(input =&gt; $ref);
    # Passes
    is( [$ref], [$check], "The array contains the exact ref we want" );
    # Fails, they both may be empty hashes, but we are looking for a specific
    # reference.
    is( [{}], [$check], "This will fail");</code></pre><h2>SOURCE</h2>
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
