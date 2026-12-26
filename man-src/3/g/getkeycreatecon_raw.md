---

title: "getkeycreatecon_raw(3)"
name: "getkeycreatecon_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getkeycreatecon_raw/"
description: "getkeycreatecon, setkeycreatecon – get or set the SELinux security context used for creating a new kernel keyrings"
---

<p>getkeycreatecon, setkeycreatecon – get or set the SELinux security context used for creating a new kernel keyrings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getkeycreatecon(char **con);
int getkeycreatecon_raw(char **con);
int setkeycreatecon(const char *context);
int setkeycreatecon_raw(const char
  *context);</code></pre><h2>DESCRIPTION</h2>
<p><b>getkeycreatecon</b>() retrieves the context used for creating a new kernel keyring. This returned context should be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3) if non-NULL. <b>getkeycreatecon</b>() sets *con to NULL if no keycreate context has been explicitly set by the program (i.e. using the default policy behavior).</p>
<p><b>setkeycreatecon</b>() sets the context used for creating a new kernel keyring. NULL can be passed to <b>setkeycreatecon</b>() to reset to the default policy behavior. The keycreate context is automatically reset after the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), so a program doesn't need to explicitly sanitize it upon startup.</p>
<p><b>setkeycreatecon</b>() can be applied prior to library functions that internally perform an file creation, in order to set an file context on the objects.</p>
<p><b>getkeycreatecon_raw</b>() and <b>setkeycreatecon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p>
<p><b>Note:</b> Signal handlers that perform a <b>setkeycreatecon</b>() must take care to save, reset, and restore the keycreate context to avoid unexpected behavior.</p>
<p><b>Note:</b> Contexts are thread specific.</p> <h2>RETURN VALUE</h2>
<p>On error -1 is returned. On success 0 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-getcon/">getcon</a></b>(3), <b><a href="/docs/linux/man/3-getexeccon/">getexeccon</a></b>(3)</p>
