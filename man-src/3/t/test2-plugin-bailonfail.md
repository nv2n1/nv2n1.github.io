---
title: "Test2::Plugin::BailOnFail(3)"
name: "test2-plugin-bailonfail"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-bailonfail/"
description: "Test2::Plugin::BailOnFail – Automatically bail out of testing on the first test failure."
---

<p>Test2::Plugin::BailOnFail – Automatically bail out of testing on the first test failure.</p> <h2>DESCRIPTION</h2>
<p>This module will issue a bailout event after the first test failure. This will prevent your tests from continuing. The bailout runs when the context is released; that is, it will run when the test function you are using, such as ok(), returns. This gives the tools the ability to output any extra diagnostics they may need.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test2::Plugin::BailOnFail;
    ok(1, "pass");
    ok(0, "fail");
    ok(1, "Will not run");</code></pre><h2>SOURCE</h2>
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
