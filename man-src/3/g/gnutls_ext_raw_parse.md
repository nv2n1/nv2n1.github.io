---
title: "gnutls_ext_raw_parse(3)"
name: "gnutls_ext_raw_parse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_ext_raw_parse/"
description: "gnutls_ext_raw_parse – API function"
---

<p>gnutls_ext_raw_parse – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
int gnutls_ext_raw_parse(void * ctx, gnutls_ext_raw_process_func cb, const gnutls_datum_t * data, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>void * ctx</dt> 
<dd>a pointer to pass to callback function</dd> 
<dt>gnutls_ext_raw_process_func cb</dt> 
<dd>callback function to process each extension found</dd> 
<dt>const gnutls_datum_t * data</dt> 
<dd>TLS extension data</dd> 
<dt>unsigned int flags</dt> 
<dd>should be zero or <b>GNUTLS_EXT_RAW_FLAG_TLS_CLIENT_HELLO</b> or <b>GNUTLS_EXT_RAW_FLAG_DTLS_CLIENT_HELLO</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function iterates through the TLS extensions as passed in <br/> <i>data</i> , passing the individual extension data to callback. The <br/> <i>data</i> must conform to Extension extensions&lt;0..2^16-1&gt; format.</p>
<p>If flags is <b>GNUTLS_EXT_RAW_TLS_FLAG_CLIENT_HELLO</b> then this function will parse the extension data from the position, as if the packet in <br/> <i>data</i> is a client hello (without record or handshake headers) - as provided by <b>gnutls_handshake_set_hook_function()</b>.</p>
<p>The return value of the callback will be propagated.</p> <h2>RETURNS</h2>
<p><b>GNUTLS_E_SUCCESS</b> on success, or an error code. On unknown flags it returns <b>GNUTLS_E_INVALID_REQUEST</b>.</p> <h2>SINCE</h2>
<p>3.6.3</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
