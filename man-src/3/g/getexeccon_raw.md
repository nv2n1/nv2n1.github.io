---

title: "getexeccon_raw(3)"
name: "getexeccon_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getexeccon_raw/"
description: "getexeccon, setexeccon – get or set the SELinux security context used for executing a new process"
---

<p>getexeccon, setexeccon – get or set the SELinux security context used for executing a new process</p>
<p>rpm_execcon - run a helper for rpm in an appropriate security context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getexeccon(char **context);
int getexeccon_raw(char **context);
int setexeccon(const char *context);
int setexeccon_raw(const char *context);
int setexecfilecon(const char *filename, const
    char *fallback_type);
int rpm_execcon(unsigned int verified, const char
    *filename, char *const argv[], char *const
    envp[]);</code></pre><h2>DESCRIPTION</h2>
<p><b>getexeccon</b>() retrieves the context used for executing a new process. This returned context should be freed with <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3) if non-NULL. <b>getexeccon</b>() sets <b>*</b><i>context</i> to NULL if no exec context has been explicitly set by the program (i.e., using the default policy behavior).</p>
<p><b>setexeccon</b>() sets the context used for the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call. NULL can be passed to <b>setexeccon</b>() to reset to the default policy behavior. The exec context is automatically reset after the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), so a program doesn't need to explicitly sanitize it upon startup.</p>
<p><b>setexeccon</b>() can be applied prior to library functions that internally perform an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), e.g., <b>execl</b>*(3), <b>execv</b>*(3), <b><a href="/docs/linux/man/3-popen/">popen</a></b>(3), in order to set an exec context for that operation.</p>
<p><b>getexeccon_raw</b>() and <b>setexeccon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.</p>
<p><b>Note:</b> Signal handlers that perform an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) must take care to save, reset, and restore the exec context to avoid unexpected behavior.</p>
<p><b>setexecfilecon</b>() sets the context used for the next <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) call, based on the policy for the <i>filename</i>, and falling back to a new context with a <i>fallback_type</i> in case there is no transition.</p>
<p><b>rpm_execcon</b>() is deprecated; please use <b>setexecfilecon</b>() in conjunction with <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2) in all new code. This function runs a helper for rpm in an appropriate security context. The verified parameter should contain the return code from the signature verification (0 == ok, 1 == notfound, 2 == verifyfail, 3 == nottrusted, 4 == nokey), although this information is not yet used by the function. The function determines the proper security context for the helper based on policy, sets the exec context accordingly, and then executes the specified filename with the provided argument and environment arrays.</p> <h2>RETURN VALUE</h2>
<p>On failure, -1 is returned and <i>errno</i> is set appropriately.</p>
<p>On success <b>getexeccon</b>(), <b>setexeccon</b>() and <b>setexecfilecon</b>() return 0. <b>rpm_execcon</b>() only returns upon errors, as it calls <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-getcon/">getcon</a></b>(3)</p>
