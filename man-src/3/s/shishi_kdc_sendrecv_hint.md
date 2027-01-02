---
title: "shishi_kdc_sendrecv_hint(3)"
name: "shishi_kdc_sendrecv_hint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shishi_kdc_sendrecv_hint/"
description: "shishi_kdc_sendrecv_hint – API function"
---

<p>shishi_kdc_sendrecv_hint – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;shishi.h&gt;
int shishi_kdc_sendrecv_hint(Shishi * handle, const char * realm, const char * indata, size_t inlen, char ** outdata, size_t * outlen, Shishi_tkts_hint * hint);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Shishi * handle</dt> 
<dd>Shishi library handle create by <b>shishi_init()</b>.</dd> 
<dt>const char * realm</dt> 
<dd>string with realm name.</dd> 
<dt>const char * indata</dt> 
<dd>Packet to send to KDC.</dd> 
<dt>size_t inlen</dt> 
<dd>Length of <i>indata</i>.</dd> 
<dt>char ** outdata</dt> 
<dd>Newly allocated string with data returned from KDC.</dd> 
<dt>size_t * outlen</dt> 
<dd>Length of <i>outdata</i>.</dd> 
<dt>Shishi_tkts_hint * hint</dt> 
<dd>a <b>Shishi_tkts_hint</b> structure with flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Send packet to KDC for realm and receive response. The code finds KDC addresses from configuration file, then by querying for SRV records for the realm, and finally by using the realm name as a hostname.</p> <h2>RETURNS</h2>
<p><b>SHISHI_OK</b> on success, <b>SHISHI_KDC_TIMEOUT</b> if a timeout was reached, or other errors.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-shishi@gnu.org&gt;. GNU Shishi home page: http://www.gnu.org/software/shishi/ General help using GNU software: http://www.gnu.org/gethelp/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2022 Simon Josefsson. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>shishi</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>shishi</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info shishi</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
