---
title: "pskc_get_device_expirydate(3)"
name: "pskc_get_device_expirydate"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_get_device_expirydate/"
description: "pskc_get_device_expirydate – API function"
---

<p>pskc_get_device_expirydate – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
const struct tm * pskc_get_device_expirydate(pskc_key_t * key);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle, from <b>pskc_get_keypackage()</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Get the PSKC KeyPackage DeviceInfo ExpiryDate. This element denote the end date of a device (such as the one on a payment card, used when issue numbers are not printed on cards).</p> <h2>RETURNS</h2>
<p>a constant struct (must not be deallocated) holding the content, or NULL if not set.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
