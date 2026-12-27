---
title: "ExtUtils::MM_UWIN(3)"
name: "extutils-mm_uwin"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_uwin/"
description: "ExtUtils::MM_UWIN – U/WIN specific subclass of ExtUtils::MM_Unix"
---

<p>ExtUtils::MM_UWIN – U/WIN specific subclass of ExtUtils::MM_Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  Don't use this module directly.
  Use ExtUtils::MM and let it choose.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Unix which contains functionality for the AT&amp;T U/WIN UNIX on Windows environment.</p>
<p>Unless otherwise stated it works just like ExtUtils::MM_Unix.</p> <h3>Overridden methods</h3>
<dl> 
<dt>os_flavor</dt> 
<dd>In addition to being Unix, we're U/WIN.</dd> 
<dt><b>replace_manpage_separator</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MM_Win32, ExtUtils::MakeMaker</p>
