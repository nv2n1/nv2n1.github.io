---
title: "ExtUtils::MM_DOS(3)"
name: "extutils-mm_dos"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_dos/"
description: "ExtUtils::MM_DOS – DOS specific subclass of ExtUtils::MM_Unix"
---

<p>ExtUtils::MM_DOS – DOS specific subclass of ExtUtils::MM_Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  Don't use this module directly.
  Use ExtUtils::MM and let it choose.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Unix which contains functionality for DOS.</p>
<p>Unless otherwise stated, it works just like ExtUtils::MM_Unix.</p> <h3>Overridden methods</h3>
<dl> 
<dt>os_flavor</dt> 
 
<dt><b>replace_manpage_separator</b></dt> 
<dd>Generates Foo__Bar.3 style man page names</dd> 
<dt>xs_static_lib_is_xs</dt> 

</dl> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MM_Unix, ExtUtils::MakeMaker</p>
