---
title: "ExtUtils::MM_BeOS(3)"
name: "extutils-mm_beos"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_beos/"
description: "ExtUtils::MM_BeOS – methods to override UN*X behaviour in ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_BeOS – methods to override UN*X behaviour in ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::MM_BeOS; # Done internally by ExtUtils::MakeMaker if needed</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p>
<dl> 
<dt>os_flavor</dt> 
<dd>BeOS is BeOS.</dd> 
<dt>init_linker</dt> 
<dd>libperl.a equivalent to be linked to dynamic extensions.</dd>
</dl>
