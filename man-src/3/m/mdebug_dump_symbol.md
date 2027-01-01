---
title: "mdebug_dump_symbol(3)"
name: "mdebug_dump_symbol"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdebug_dump_symbol/"
description: "mdebug_dump_symbol –"
---

<p>mdebug_dump_symbol –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MSymbol mdebug_dump_symbol (MSymbol symbol, int indent)</code></pre><h2>DESCRIPTION</h2>
<p>Dump a symbol. The <b>mdebug_dump_symbol()</b> function prints symbol <b>symbol</b> in a human readable way to the stderr or to what specified by the environment variable MDEBUG_OUTPUT_FILE. <b>indent</b> specifies how many columns to indent the lines but the first one.</p> <h2>RETURN VALUE</h2>
<p>This function returns <b>symbol</b>.</p> <h2>ERRORS</h2>
<p>MERROR_DEBUG</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
