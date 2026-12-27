---
title: "gnutls_audit_push_context(3)"
name: "gnutls_audit_push_context"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_audit_push_context/"
description: "gnutls_audit_push_context – API function"
---

<p>gnutls_audit_push_context – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_audit_push_context(long context);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>long context</dt> 
<dd>an opaque context</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Push a new crypto-auditing context to the thread-local context stack. The call must match the following <b>gnutls_audit_pop_context()</b> call. This is useful for the applications that define their own probe points for application level protocols.</p> <h2>SINCE</h2>
<p>3.8.11</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
