---
title: "Call::Context(3)"
name: "call-context"
section: "3"
letter: "c"
url: "/docs/linux/man/3-call-context/"
description: "Call::Context – Sanity-check calling context"
---

<p>Call::Context – Sanity-check calling context</p> <h2>SYNOPSIS</h2>
<pre><code>    use Call::Context;
    sub gives_a_list {
        # Will die() if the context is not list.
        Call::Context::must_be_list();
        return (1, 2, 3);
    }
    gives_a_list();             # die()s: incorrect context (void)
    my $v = gives_a_list();     # die()s: incorrect context (scalar)
    my @list = gives_a_list();  # lives
    #----------------------------------------------------------------------
    sub scalar_is_bad {
        # Will die() if the context is scalar.
        Call::Context::must_not_be_scalar();
        return (1, 2, 3);
    }
    scalar_is_bad();            # die()s: incorrect context (void)
    my $v = scalar_is_bad();    # die()s: incorrect context (scalar)
    my @list = scalar_is_bad(); # lives</code></pre><h2>DESCRIPTION</h2>
<p>If your function only expects to return a list, then a call in some other context is, by definition, an error. The problem is that, depending on how the function is written, it may actually do something expected in testing, but then in production act differently.</p> <h2>FUNCTIONS</h2> <h3><b>must_be_list()</b></h3>
<p>die()s if the calling function is itself called outside list context. (See the SYNOPSIS for examples.)</p> <h3><b>must_not_be_scalar()</b></h3>
<p>die()s if the calling function is itself called in scalar context. (See the SYNOPSIS for examples.)</p> <h2>EXCEPTIONS</h2>
<p>This module throws instances of &quot;Call::Context::X&quot;. &quot;Call::Context::X&quot; is overloaded to stringify; however, to keep memory usage low, &quot;overload&quot; is not loaded until instantiation.</p> <h2>REPOSITORY</h2>
<p>https://github.com/FGasper/p5-Call-Context</p> <h2>LICENSE</h2>
<p>This module is licensed under the MIT License.</p>
