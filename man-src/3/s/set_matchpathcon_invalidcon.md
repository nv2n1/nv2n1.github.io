---
title: "set_matchpathcon_invalidcon(3)"
name: "set_matchpathcon_invalidcon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_matchpathcon_invalidcon/"
description: "set_matchpathcon_flags, set_matchpathcon_invalidcon, set_matchpathcon_printf – set flags controlling the operation of matchpathcon or matchpathcon_index and configure the behaviour of validity checking and error displaying"
---

<p>set_matchpathcon_flags, set_matchpathcon_invalidcon, set_matchpathcon_printf – set flags controlling the operation of matchpathcon or matchpathcon_index and configure the behaviour of validity checking and error displaying</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
void set_matchpathcon_flags(unsigned int
    flags);
void set_matchpathcon_invalidcon(int (*f)(const
    char *path, unsigned lineno, char
    *context));
void set_matchpathcon_printf(void (*f)(const char
    *fmt, ...));</code></pre><h2>DESCRIPTION</h2>
<p><b>set_matchpathcon_flags</b>() sets the flags controlling the operation of <b><a href="/docs/linux/man/3-matchpathcon_init/">matchpathcon_init</a></b>(3) and subsequently <b><a href="/docs/linux/man/3-matchpathcon_index/">matchpathcon_index</a></b>(3) or <b><a href="/docs/linux/man/3-matchpathcon/">matchpathcon</a></b>(3). If the <b>MATCHPATHCON_BASEONLY</b> flag is set, then only the base file contexts configuration file will be processed, not any dynamically generated entries or local customizations.</p>

<p><b>set_matchpathcon_invalidcon</b>() sets the function used by <b><a href="/docs/linux/man/3-matchpathcon_init/">matchpathcon_init</a></b>(3) when checking the validity of a context in the file contexts configuration. If not set, then this defaults to a test based on <b><a href="/docs/linux/man/3-security_check_context/">security_check_context</a></b>(3), which checks validity against the active policy on a SELinux system. This can be set to instead perform checking based on a binary policy file, e.g. using <b><a href="/docs/linux/man/3-sepol_check_context/">sepol_check_context</a></b>(3), as is done by <b>setfiles -c.</b> The function is also responsible for reporting any such error, and may include the <i>path</i> and <i>lineno</i> in such error messages.</p>

<p><b>set_matchpathcon_printf</b>() sets the function used by <b><a href="/docs/linux/man/3-matchpathcon_init/">matchpathcon_init</a></b>(3) when displaying errors about the file contexts configuration. If not set, then this defaults to fprintf(stderr, fmt, ...). This can be set to redirect error reporting to a different destination.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-matchpathcon/">matchpathcon</a></b>(3), <b><a href="/docs/linux/man/3-matchpathcon_index/">matchpathcon_index</a></b>(3), <b><a href="/docs/linux/man/3-set_matchpathcon_invalidcon/">set_matchpathcon_invalidcon</a></b>(3), <b><a href="/docs/linux/man/3-set_matchpathcon_printf/">set_matchpathcon_printf</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-setfilecon/">setfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
