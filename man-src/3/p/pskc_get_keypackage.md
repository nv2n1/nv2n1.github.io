---
title: "pskc_get_keypackage(3)"
name: "pskc_get_keypackage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_get_keypackage/"
description: "pskc_get_keypackage – API function"
---

<p>pskc_get_keypackage – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
pskc_key_t * pskc_get_keypackage(pskc_t * container, size_t i);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>size_t i</dt> 
<dd>number of keypackage to get.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get a PSKC keypackage <b>pskc_key_t</b> handle for the <i>i</i>'th key package in <i>container</i>. <i>i</i> is zero-based, i.e., 0 refer to the first key package, 1 refer to the second key package, and so on.</p> <h2>RETURNS</h2>
<p>NULL if there is no <i>i</i>'th key package, or a valid <b>pskc_key_t</b> pointer.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
