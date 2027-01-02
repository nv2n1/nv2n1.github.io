---
title: "Test2::Harness::Util::Term(3)"
name: "test2-harness-util-term"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-util-term/"
description: "Test2::Harness::Util::Term – Terminal utilities for Test2::Harness"
---

<p>Test2::Harness::Util::Term – Terminal utilities for Test2::Harness</p> <h2>DESCRIPTION</h2>
<p>This module provides information about the terminal in which the harness is running.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Util::Term qw/USE_ANSI_COLOR/;
    if (USE_ANSI_COLOR) {
        ...
    }
    else {
        ...
    }</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$bool = <b>USE_ANSI_COLOR()</b></dt> 
<dd>True if Term::ANSIColor is available and usable.</dd>
</dl> <h2>SOURCE</h2>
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
