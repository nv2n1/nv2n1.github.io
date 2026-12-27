---
title: "ExtUtils::MM_NW5(3)"
name: "extutils-mm_nw5"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_nw5/"
description: "ExtUtils::MM_NW5 – methods to override UN*X behaviour in ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_NW5 – methods to override UN*X behaviour in ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::MM_NW5; # Done internally by ExtUtils::MakeMaker if needed</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p>
<dl> 
<dt>os_flavor</dt> 
<dd>We're Netware in addition to being Windows.</dd> 
<dt>init_platform</dt> 
<dd>Add Netware macros. <p>LIBPTH, BASE_IMPORT, NLM_VERSION, MPKTOOL, TOOLPATH, BOOT_SYMBOL, NLM_SHORT_NAME, INCLUDE, PATH, MM_NW5_REVISION</p> </dd> 
<dt>platform_constants</dt> 
<dd>Add Netware macros initialized above to the Makefile.</dd> 
<dt>static_lib_pure_cmd</dt> 
<dd>Defines how to run the archive utility</dd> 
<dt>xs_static_lib_is_xs</dt> 
 
<dt>dynamic_lib</dt> 
<dd>Override of utility methods for OS-specific work.</dd>
</dl>
