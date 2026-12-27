---
title: "dane_cert_usage_name(3)"
name: "dane_cert_usage_name"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_cert_usage_name/"
description: "dane_cert_usage_name – API function"
---

<p>dane_cert_usage_name – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
const char * dane_cert_usage_name(dane_cert_usage_t usage);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_cert_usage_t usage</dt> 
<dd>is a DANE certificate usage</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert a <b>dane_cert_usage_t</b> value to a string.</p> <h2>RETURNS</h2>
<p>a string that contains the name of the specified type, or <b>NULL</b>.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
