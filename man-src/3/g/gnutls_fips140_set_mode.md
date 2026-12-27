---
title: "gnutls_fips140_set_mode(3)"
name: "gnutls_fips140_set_mode"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_fips140_set_mode/"
description: "gnutls_fips140_set_mode – API function"
---

<p>gnutls_fips140_set_mode – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_fips140_set_mode(gnutls_fips_mode_t mode, unsigned flags);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_fips_mode_t mode</dt> 
<dd>the FIPS140-2 mode to switch to</dd> 
<dt>unsigned flags</dt> 
<dd>should be zero or <b>GNUTLS_FIPS140_SET_MODE_THREAD</b></dd>
</dl> <h2>DESCRIPTION</h2>
<p>That function is not thread-safe when changing the mode with no flags (globally), and should be called prior to creating any threads. Its behavior with no flags after threads are created is undefined.</p>
<p>When the flag <b>GNUTLS_FIPS140_SET_MODE_THREAD</b> is specified then this call will change the FIPS140-2 mode for this particular thread and not for the whole process. That way an application can utilize this function to set and reset mode for specific operations.</p>
<p>This function never fails but will be a no-op if used when the library is not in FIPS140-2 mode. When asked to switch to unknown values for <i>mode</i> or to <b>GNUTLS_FIPS140_SELFTESTS</b> mode, the library switches to <b>GNUTLS_FIPS140_STRICT</b> mode.</p> <h2>SINCE</h2>
<p>3.6.2</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
