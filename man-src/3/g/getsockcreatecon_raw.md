---

title: "getsockcreatecon_raw(3)"
name: "getsockcreatecon_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getsockcreatecon_raw/"
description: "getsockcreatecon, setsockcreatecon – get or set the SELinux security context used for creating a new labeled sockets"
---

<p>getsockcreatecon, setsockcreatecon – get or set the SELinux security context used for creating a new labeled sockets</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getsockcreatecon(char **con);
int getsockcreatecon_raw(char **con);
int setsockcreatecon(const char
  *context);
int setsockcreatecon_raw(const char
    *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>getsockcreatecon</b>() retrieves the context used for creating a new labeled network socket. This returned context should be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3) if non-NULL. <b>getsockcreatecon</b>() sets *con to NULL if no sockcreate context has been explicitly set by the program (i.e. using the default policy behavior).</p>
<p><b>setsockcreatecon</b>() sets the context used for creating a new labeled network sockets NULL can be passed to <b>setsockcreatecon</b>() to reset to the default policy behavior. The sockcreate context is automatically reset after the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), so a program doesn't need to explicitly sanitize it upon startup.</p>
<p><b>setsockcreatecon</b>() can be applied prior to library functions that internally perform an file creation, in order to set an file context on the objects.</p>
<p><b>getsockcreatecon_raw</b>() and <b>setsockcreatecon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p>
<p><b>Note:</b> Signal handlers that perform a <b>setsockcreatecon</b>() must take care to save, reset, and restore the sockcreate context to avoid unexpected behavior.</p>
<p><b>Note:</b> Contexts are thread specific.</p>
 <h2>RETURN VALUE</h2>
<p>On error -1 is returned. On success 0 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-getcon/">getcon</a></b>(3)</p>
