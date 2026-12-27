---
title: "ExtUtils::MM_OS2(3)"
name: "extutils-mm_os2"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_os2/"
description: "ExtUtils::MM_OS2 – methods to override UN*X behaviour in ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_OS2 – methods to override UN*X behaviour in ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::MM_OS2; # Done internally by ExtUtils::MakeMaker if needed</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix for a documentation of the methods provided there. This package overrides the implementation of these methods, not the semantics.</p> <h2>METHODS</h2>
<dl> 
<dt>init_dist</dt> 
<dd>Define TO_UNIX to convert OS2 linefeeds to Unix style.</dd> 
<dt>init_linker</dt> 
 
<dt>os_flavor</dt> 
<dd>OS/2 is OS/2</dd> 
<dt>xs_static_lib_is_xs</dt> 

</dl>
