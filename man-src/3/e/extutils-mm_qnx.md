---
title: "ExtUtils::MM_QNX(3)"
name: "extutils-mm_qnx"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_qnx/"
description: "ExtUtils::MM_QNX – QNX specific subclass of ExtUtils::MM_Unix"
---

<p>ExtUtils::MM_QNX – QNX specific subclass of ExtUtils::MM_Unix</p> <h2>SYNOPSIS</h2>
<pre><code>  Don't use this module directly.
  Use ExtUtils::MM and let it choose.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Unix which contains functionality for QNX.</p>
<p>Unless otherwise stated it works just like ExtUtils::MM_Unix.</p> <h3>Overridden methods</h3>
<p><i>extra_clean_files</i></p>
<p>Add .err files corresponding to each .c file.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; with code from ExtUtils::MM_Unix</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
