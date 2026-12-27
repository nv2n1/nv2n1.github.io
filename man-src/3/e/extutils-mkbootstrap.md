---
title: "ExtUtils::Mkbootstrap(3)"
name: "extutils-mkbootstrap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mkbootstrap/"
description: "ExtUtils::Mkbootstrap – make a bootstrap file for use by DynaLoader"
---

<p>ExtUtils::Mkbootstrap – make a bootstrap file for use by DynaLoader</p> <h2>SYNOPSIS</h2>
<pre><code>  Mkbootstrap</code></pre><h2>DESCRIPTION</h2>
<p>Mkbootstrap typically gets called from an extension Makefile.</p>
<p>There is no &quot;*.bs&quot; file supplied with the extension. Instead, there may be a *_BS file which has code for the special cases, like posix for berkeley db on the NeXT.</p>
<p>This file will get parsed, and produce a maybe empty @DynaLoader::dl_resolve_using array for the current architecture. That will be extended by $BSLOADLIBS, which was computed by <b>ExtUtils::Liblist::ext()</b>. If this array still is empty, we do nothing, else we write a .bs file with an @DynaLoader::dl_resolve_using array.</p>
<p>The *_BS file can put some code into the generated &quot;*.bs&quot; file by placing it in $bscode. This is a handy 'escape' mechanism that may prove useful in complex situations.</p>
<p>If @DynaLoader::dl_resolve_using contains &quot;-L*&quot; or &quot;-l*&quot; entries then Mkbootstrap will automatically add a <b>dl_findfile()</b> call to the generated &quot;*.bs&quot; file.</p>
