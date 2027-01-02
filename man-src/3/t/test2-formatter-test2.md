---
title: "Test2::Formatter::Test2(3)"
name: "test2-formatter-test2"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-formatter-test2/"
description: "Test2::Formatter::Test2 – An alternative to TAP, used by Test2::Harness."
---

<p>Test2::Formatter::Test2 – An alternative to TAP, used by Test2::Harness.</p> <h2>DESCRIPTION</h2>
<p>This formatter is the primary formatter used for final result rendering when you use Test2::Harness. This formatter is NOT designed to have its output consumed by code/machine/harnesses. The goal of this formatter is to have output that is easily read by humans.</p> <h2>SYNOPSIS</h2>
<p>If you are running a test directly with perl and want to use this formatter:</p><pre><code>    $ perl -MTest2::Formatter::Test2 path/to/test.t</code></pre><p>You could also use the module directly in your test, but that is not recommended as your test would then be unable to be run via prove or other harnesses.</p><h2>SOURCE</h2>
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
