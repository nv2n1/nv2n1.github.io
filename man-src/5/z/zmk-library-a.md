---
title: "zmk.Library.A(5)"
name: "zmk-library-a"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-library-a/"
description: "Library.A – template for compiling C/C++/ObjC static libraries"
---

<p><code>Library.A</code> – template for compiling C/C++/ObjC static libraries</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# libName is any valid identifier.
libName.a.Sources = hello.c
$(eval $(call ZMK.Expand,Library.A,libName.a))</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is a stub.</p>
<p>When <code>configure</code> script is invoked with <i>--disable-static</i> then this template behaves as if it was empty.</p>    <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
