---
title: "pskc_set_key_data_secret(3)"
name: "pskc_set_key_data_secret"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_key_data_secret/"
description: "pskc_set_key_data_secret – API function"
---

<p>pskc_set_key_data_secret – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_set_key_data_secret(pskc_key_t * key, const char * data, size_t len);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd> 
<dt>const char * data</dt> 
<dd>the byte array with the key to set, of <i>len</i> length.</dd> 
<dt>size_t len</dt> 
<dd>length of <i>data</i> byte array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage Key Data Secret value. The <i>data</i> data is copied into the <i>key</i> handle, so you may modify or deallocate the <i>data</i> pointer after calling this function. The data is base64 encoded by this function. On errors, the old secret is not modified.</p> <h2>RETURNS</h2>
<p><b>PSKC_BASE64_ERROR</b> on base64 encoding errors, <b>PSKC_MALLOC_ERROR</b> on memory allocation errors, or <b>PSKC_OK</b> on success.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
