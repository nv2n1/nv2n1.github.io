---
title: "dane_state_set_dlv_file(3)"
name: "dane_state_set_dlv_file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_state_set_dlv_file/"
description: "dane_state_set_dlv_file – API function"
---

<p>dane_state_set_dlv_file – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_state_set_dlv_file(dane_state_t s, const char * file);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_state_t s</dt> 
<dd>The structure to be deinitialized</dd> 
<dt>const char * file</dt> 
<dd>The file holding the DLV keys.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will set a file with trusted keys for DLV (DNSSEC Lookaside Validation).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
