---
title: "pskc_add_keypackage(3)"
name: "pskc_add_keypackage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_add_keypackage/"
description: "pskc_add_keypackage – API function"
---

<p>pskc_add_keypackage – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_add_keypackage(pskc_t * container, pskc_key_t ** key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>pskc_key_t ** key</dt> 
<dd>pointer to <b>pskc_key_t</b> key package handle.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Add a new a PSKC keypackage to the <i>container</i> and give back a <b>pskc_key_t</b> handle.</p> <h2>RETURNS</h2>
<p><b>PSKC_MALLOC_ERROR</b> on memory allocation errors, or <b>PSKC_OK</b> on success.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
