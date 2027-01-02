---
title: "KinoSearch1::Store::RAMInvIndex(3)"
name: "kinosearch1-store-raminvindex"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-store-raminvindex/"
description: "KinoSearch1::Store::RAMInvIndex – in-memory InvIndex"
---

<p>KinoSearch1::Store::RAMInvIndex – in-memory InvIndex</p> <h2>SYNOPSIS</h2>
<pre><code>    my $invindex = KinoSearch1::Store::RAMInvIndex-&gt;new(
        path   =&gt; '/path/to/invindex',
    );
    # or...
    my $invindex = KinoSearch1::Store::RAMInvIndex-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>RAMInvIndex is an entirely in-memory implementation of KinoSearch1::Store::InvIndex. It serves two main purposes.</p>
<p>First, it's possible to load an existing FSInvIndex into memory, which can improve search-speed -- if you have that kind of RAM to spare. Needless to say, any FSInvIndex you try to load this way should be appropriately modest in size.</p>
<p>Second, RAMInvIndex is handy for testing and development.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Create a RAMInvIndex object. &quot;new&quot; takes one optional parameter, &quot;path&quot;. If &quot;path&quot; is supplied, KinoSearch1 will try to read an FSInvIndex at that location into memory.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
