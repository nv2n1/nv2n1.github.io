---
title: "gnutls_audit_current_context(3)"
name: "gnutls_audit_current_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_audit_current_context/"
description: "gnutls_audit_current_context – API function"
---

<p>gnutls_audit_current_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
long gnutls_audit_current_context( void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt> void</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Return the current crypto-auditing context from the thread-local context stack. This is useful for the applications that define their own probe points for application level protocols.</p> <h2>RETURNS</h2>
<p>an opaque context</p> <h2>SINCE</h2>
<p>3.8.11</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
