---
title: "Test2::Harness::Runner::Constants(3)"
name: "test2-harness-runner-constants"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-constants/"
description: "Test2::Harness::Runner::Constants – Constants shared between multiple runner modules."
---

<p>Test2::Harness::Runner::Constants – Constants shared between multiple runner modules.</p> <h2>DESCRIPTION</h2>
<p>Export some common structures.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Runner::Constants qw/CATEGORIES DURATIONS/;
    if (CATEGORIES-&gt;{$cat}) {
        print "$cat is valid\n";
    }
    else {
        print "$cat is not valid\n";
    }</code></pre><h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
