---
title: "minput_lookup(3)"
name: "minput_lookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_lookup/"
description: "minput_lookup –"
---

<p>minput_lookup –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int minput_lookup (MInputContext * ic, MSymbol key, void * arg, MText * mt)</code></pre><h2>DESCRIPTION</h2>
<p>Look up a text produced in the input context. The <b>minput_lookup()</b> function looks up a text in the input context <b>ic</b>. <b>key</b> must be identical to the one that was used in the previous call of <b>minput_filter()</b>.</p>
<p>If a text was produced by the input method, it is concatenated to M-text <b>mt</b>.</p>
<p>This function calls <b>MInputDriver::lookup</b> .</p> <h2>RETURN VALUE</h2>
<p>If <b>key</b> was correctly handled by the input method, this function returns 0. Otherwise, it returns -1, even though some text might be produced in <b>mt</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
