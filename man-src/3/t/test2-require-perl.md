---
title: "Test2::Require::Perl(3)"
name: "test2-require-perl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-require-perl/"
description: "Test2::Require::Perl – Skip the test unless the necessary version of Perl is installed."
---

<p>Test2::Require::Perl – Skip the test unless the necessary version of Perl is installed.</p> <h2>DESCRIPTION</h2>
<p>Sometimes you have tests that are nice to run, but depend on a certain version of Perl. This package lets you run the test conditionally, depending on if the correct version of Perl is available.</p> <h2>SYNOPSIS</h2>
<pre><code>    # Skip the test unless perl 5.10 or greater is installed.
    use Test2::Require::Perl 'v5.10';
    # Enable 5.10 features.
    use v5.10;</code></pre><h2>SOURCE</h2>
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
