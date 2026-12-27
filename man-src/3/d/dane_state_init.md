---
title: "dane_state_init(3)"
name: "dane_state_init"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dane_state_init/"
description: "dane_state_init – API function"
---

<p>dane_state_init – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/dane.h&gt;
int dane_state_init(dane_state_t * s, unsigned int flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>dane_state_t * s</dt> 
<dd>The structure to be initialized</dd> 
<dt>unsigned int flags</dt> 
<dd>flags from the <b>dane_state_flags</b> enumeration</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This function will initialize the backend resolver. It is intended to be used in scenarios where multiple resolvings occur, to optimize against multiple re-initializations.</p> <h2>RETURNS</h2>
<p>On success, <b>DANE_E_SUCCESS</b> (0) is returned, otherwise a negative error value.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
