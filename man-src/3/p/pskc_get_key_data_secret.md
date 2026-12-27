---
title: "pskc_get_key_data_secret(3)"
name: "pskc_get_key_data_secret"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_get_key_data_secret/"
description: "pskc_get_key_data_secret – API function"
---

<p>pskc_get_key_data_secret – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
const char * pskc_get_key_data_secret(pskc_key_t * key, size_t * len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>size_t * len</dt> 
<dd>pointer to output variable with length of returned data.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the PSKC KeyPackage Key Data Secret value. If <i>len</i> is not set, the caller can only use the returned value for comparison against NULL to check whether the field is present or not.</p> <h2>RETURNS</h2>
<p>a constant string (must not be deallocated) holding the content of length *<i>len</i>, or NULL if not set.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
