---
title: "mconv_reset_converter(3)"
name: "mconv_reset_converter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mconv_reset_converter/"
description: "mconv_reset_converter –"
---

<p>mconv_reset_converter –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mconv_reset_converter (MConverter * converter)</code></pre><h2>DESCRIPTION</h2>
<p>Reset a code converter. The <b>mconv_reset_converter()</b> function resets code converter <b>converter</b> to the initial state.</p> <h2>RETURN VALUE</h2>
<p>If <b>converter-&gt;coding</b> has its own reseter function, <b>mconv_reset_converter()</b> returns the result of that function applied to <b>converter</b>. Otherwise it returns 0.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
