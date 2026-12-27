---
title: "ne_ssl_readable_dname(3)"
name: "ne_ssl_readable_dname"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_ssl_readable_dname/"
description: "ne_ssl_readable_dname, ne_ssl_dname_cmp – SSL distinguished name handling"
---

<p>ne_ssl_readable_dname, ne_ssl_dname_cmp – SSL distinguished name handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_ssl.h&gt;
const char *ne_ssl_readable_dname(const ne_ssl_dname *dname);
int ne_ssl_dname_cmp(const ne_ssl_dname *dn1, const ne_ssl_dname *dn2);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_ssl_readable_dname</b> function creates a single-line, human-readable string out of an <b>ne_ssl_dname</b> object. The returned string is <b>malloc</b>()-allocated, and must be <b>free</b>()d by the caller.</p>
<p>The <b>ne_ssl_dname_cmp</b> function compares two distinguished names, and returns zero if they are equal, or non-zero otherwise.</p> <h2>RETURN VALUE</h2>
<p><b>ne_ssl_readable_dname</b> returns a <b>malloc</b>-allocated string, and never NULL.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/3-ne_ssl_cert_subject/">ne_ssl_cert_subject</a></b>(3) for an example use of <b>ne_ssl_readable_dname</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_ssl_cert_subject/">ne_ssl_cert_subject</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
