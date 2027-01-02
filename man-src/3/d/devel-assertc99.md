---
title: "Devel::AssertC99(3)"
name: "devel-assertc99"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-assertc99/"
description: "Devel::AssertC99 – C99 is available"
---

<p>Devel::AssertC99 – C99 is available</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Build;
    use Devel::AssertC99; # &lt;== check at here
    my $builder = Module::Build-&gt;new(
        configure_requires =&gt; {
            'Devel::AssertC99',
        },
        ...
    );
    $builder-&gt;create_build_script;</code></pre><h2>DESCRIPTION</h2>
<p>This module checks C99 compiler's availability. If it's not available, exit with code 0.</p>
<p>It makes CPAN testers status as N/A.</p>
