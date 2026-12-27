---
title: "dane_query_tlsa(3)"
name: "dane_query_tlsa"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_query_tlsa/"
description: "dane_query_tlsa – API function"
---

<p>dane_query_tlsa – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_query_tlsa(dane_state_t s, dane_query_t * r, const char * host, const char * proto, unsigned int port);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_state_t s</dt> 
<dd>The DANE state structure</dd> 
<dt>dane_query_t * r</dt> 
<dd>A structure to place the result</dd> 
<dt>const char * host</dt> 
<dd>The host name to resolve.</dd> 
<dt>const char * proto</dt> 
<dd>The protocol type (tcp, udp, etc.)</dd> 
<dt>unsigned int port</dt> 
<dd>The service port number (eg. 443).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will query the DNS server for the TLSA (DANE) data for the given host.</p> <h2>RETURNS</h2>
<p>On success, <b>DANE_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
