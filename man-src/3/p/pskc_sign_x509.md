---
title: "pskc_sign_x509(3)"
name: "pskc_sign_x509"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pskc_sign_x509/"
description: "pskc_sign_x509 – API function"
---

<p>pskc_sign_x509 – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pskc.h&gt;
int pskc_sign_x509(pskc_t * container, const char * key_file, const char * cert_file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>pskc_t * container</dt> 
<dd>a <b>pskc_t</b> handle, from <b>pskc_init()</b>.</dd> 
<dt>const char * key_file</dt> 
<dd>filename of file containing private key.</dd> 
<dt>const char * cert_file</dt> 
<dd>filename of file containing corresponding X.509 certificate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sign PSKC data using X.509 certificate and private key.</p> <h2>RETURNS</h2>
<p>On success, <b>PSKC_OK</b> (zero) is returned, or an error code.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;oath-toolkit-help@nongnu.org&gt;. libpskc home page: https://oath-toolkit.codeberg.page/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2026 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
