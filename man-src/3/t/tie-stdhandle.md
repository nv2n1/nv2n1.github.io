---
title: "Tie::StdHandle(3)"
name: "tie-stdhandle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-stdhandle/"
description: "Tie::StdHandle – base class definitions for tied handles"
---

<p>Tie::StdHandle – base class definitions for tied handles</p> <h2>SYNOPSIS</h2>
<pre><code>    package NewHandle;
    require Tie::Handle;
    @ISA = qw(Tie::Handle);
    sub READ { ... }            # Provide a needed method
    sub TIEHANDLE { ... }       # Overrides inherited method
    package main;
    tie *FH, 'NewHandle';</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tie::StdHandle</b> package provide most methods for file handles described in perltie (the exceptions are &quot;UNTIE&quot; and &quot;DESTROY&quot;). It causes tied file handles to behave exactly like standard file handles and allow for selective overwriting of methods.</p>
