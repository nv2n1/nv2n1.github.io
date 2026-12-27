---
title: "ExtUtils::MM_OS390(3)"
name: "extutils-mm_os390"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_os390/"
description: "ExtUtils::MM_OS390 – OS390 specific subclass of ExtUtils::MM_Unix"
---

<p>ExtUtils::MM_OS390 – OS390 specific subclass of ExtUtils::MM_Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  Don't use this module directly.
  Use ExtUtils::MM and let it choose.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Unix which contains functionality for OS390.</p>
<p>Unless otherwise stated it works just like ExtUtils::MM_Unix.</p> <h3>Overriden methods</h3>
<dl> 
<dt>xs_make_dynamic_lib</dt> 
<dd>Defines the recipes for the &quot;dynamic_lib&quot; section.</dd>
</dl> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
