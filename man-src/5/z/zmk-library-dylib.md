---
title: "zmk.Library.DyLib(5)"
name: "zmk-library-dylib"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zmk-library-dylib/"
description: "Library.So – template for compiling C/C++/ObjC shared Mach-O libraries"
---

<p><code>Library.So</code> – template for compiling C/C++/ObjC shared Mach-O libraries</p> <h2>SYNOPSIS</h2>
<pre><code>include z.mk
# libName is any valid identifier.
libName.dylib.Sources = hello.c
$(eval $(call ZMK.Expand,Library.DyLib,libName.dylib))</code></pre><h2>DESCRIPTION</h2>
<p>This manual page is a stub.</p>
<p>When <code>configure</code> script is invoked with <i>--disable-shared</i> then this template behaves as if it was empty.</p>    <h2>AUTHORS</h2>
<p>Zygmunt Krynicki &lt;<a href="mailto:me@zygoon.pl">me@zygoon.pl</a>&gt;</p>
