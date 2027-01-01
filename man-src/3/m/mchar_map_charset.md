---
title: "mchar_map_charset(3)"
name: "mchar_map_charset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchar_map_charset/"
description: "mchar_map_charset –"
---

<p>mchar_map_charset –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchar_map_charset (MSymbol charset_name, void(*)(int from, int to, void *arg) func, void * func_arg)</code></pre><h2>DESCRIPTION</h2>
<p>Call a function for all the characters in a specified charset. The mcharset_map_chars() function calls <b>func</b> for all the characters in the charset named <b>charset_name</b>. A call is done for a chunk of consecutive characters rather than character by character.</p>
<p><b>func</b> receives three arguments: <b>from</b>, <b>to</b>, and <b>arg</b>. <b>from</b> and <b>to</b> specify the range of character codes in <b>charset</b>. <b>arg</b> is the same as <b>func_arg</b>.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, mcharset_map_chars() returns 0. Otherwise, it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_CHARSET</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
