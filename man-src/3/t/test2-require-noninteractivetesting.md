---
title: "Test2::Require::NonInteractiveTesting(3)"
name: "test2-require-noninteractivetesting"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require-noninteractivetesting/"
description: "Test2::Require::NonInteractiveTesting – Only run a test when the NONINTERACTIVE_TESTING environment variable is set."
---

<p>Test2::Require::NonInteractiveTesting – Only run a test when the NONINTERACTIVE_TESTING environment variable is set.</p> <h2>DESCRIPTION</h2>
<p>It is common practice to write tests that are only run when the NONINTERACTIVE_TESTING environment variable is set. This module automates the (admittedly trivial) work of creating such a test.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Require::NonInteractiveTesting;
    ...
    done_testing;</code></pre><h2>SOURCE</h2>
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
