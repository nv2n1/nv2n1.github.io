---
title: "pskc_verify_x509crt(3)"
name: "pskc_verify_x509crt"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_verify_x509crt/"
description: "pskc_verify_x509crt – API function"
---

<p>pskc_verify_x509crt – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_verify_x509crt(pskc_t * container, const char * cert_file, int * valid_signature);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>const char * cert_file</dt> 
<dd>filename of file containing trusted X.509 certificate.</dd> 
<dt>int * valid_signature</dt> 
<dd>output variable with result of verification.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Verify signature in PSKC data against trusted X.509 certificate.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
