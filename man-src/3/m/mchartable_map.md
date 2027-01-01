---
title: "mchartable_map(3)"
name: "mchartable_map"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mchartable_map/"
description: "mchartable_map –"
---

<p>mchartable_map –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mchartable_map (MCharTable * table, void * ignore, void(*)(int, int, void *, void *) func, void * func_arg)</code></pre><h2>DESCRIPTION</h2>
<p>Call a function for characters in a chartable. The <b>mchartable_map()</b> function calls function <b>func</b> for characters in chartable <b>table</b>. No function call occurs for characters that have value <b>ignore</b> in <b>table</b>. Comparison of <b>ignore</b> and character value is done with the operator ==. Be careful when you use string literals or pointers.</p>
<p>Instead of calling <b>func</b> for each character, <b>mchartable_map()</b> tries to optimize the number of function calls, i.e. it makes a single function call for a chunk of characters when those consecutive characters have the same value.</p>
<p>No matter how long the character chunk is, <b>func</b> is called with four arguments; <b>from</b>, <b>to</b>, <b>val</b>, and <b>arg</b>. <b>from</b> and <b>to</b> (both inclusive) defines the range of characters that have value <b>val</b>. <b>arg</b> is the same as <b>func_arg</b>.</p> <h2>RETURN VALUE</h2>
<p>This function always returns 0.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
