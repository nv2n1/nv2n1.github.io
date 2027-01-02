---
title: "B::ConstOptree(3)"
name: "b-constoptree"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-constoptree/"
description: "B::ConstOptree – Optree constant folding for $^O, $^V, and $]"
---

<p>B::ConstOptree – Optree constant folding for $^O, $^V, and $]</p> <h2>SYNOPSIS</h2>
<pre><code> $ perl -MO=ConstOptree -MO=Deparse} -e \
        'require ($^O eq "MSWin32" ? "Win32.pm" : "POSIX.pm")'
 require 'POSIX.pm';
 -e syntax OK</code></pre><h2>DESCRIPTION</h2>
<p>This module propagates constant folding for $^O, $^V, and $] variables by installing custom PL_check handlers for numeric and string comparison opcodes. In the handlers, references to $^O, $^V, and $] arguments are replaced with constant terms like &quot;linux&quot;, v5.16.1, and 5.016001, respectively.</p> <h2>CAVEATS</h2>
<p>Since regexp matching is not subject to constant folding, expressions like &quot;$^O =~ /win32/i&quot; will not be reduced.</p> <h2>AUTHOR</h2>
<p>Written by Alexey Tourbin &lt;at@altlinux.org&gt;.</p> <h2>COPYING</h2>
<p>Copyright (c) 2012 Alexey Tourbin</p>
<p>This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
