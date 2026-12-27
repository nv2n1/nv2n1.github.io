---
title: "pskc_set_device_serialno(3)"
name: "pskc_set_device_serialno"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_set_device_serialno/"
description: "pskc_set_device_serialno – API function"
---

<p>pskc_set_device_serialno – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
void pskc_set_device_serialno(pskc_key_t * key, const char * serialno);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_key_t * key</dt> 
<dd>a <b>pskc_key_t</b> handle from, e.g., <b>pskc_add_keypackage()</b>.</dd> 
<dt>const char * serialno</dt> 
<dd>string with serial number to set.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the PSKC KeyPackage DeviceInfo SerialNo value. This element indicates the serial number of the device.</p>
<p>The pointer is stored in <i>container</i>, not a copy of the data, so you must not deallocate the data before another call to this function or the last call to any function using <i>container</i>.</p> <h2>SINCE</h2>
<p>2.2.0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
