---

title: "getpeercon_raw(3)"
name: "getpeercon_raw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpeercon_raw/"
description: "getcon, getprevcon, getpidcon – get SELinux security context of a process"
---

<p>getcon, getprevcon, getpidcon – get SELinux security context of a process</p>
<p>freecon, freeconary - free memory associated with SELinux security contexts</p>
<p>getpeercon - get security context of a peer socket</p>
<p>setcon - set current security context of a process</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int getcon(char **context);
int getcon_raw(char **context);
int getprevcon(char **context);
int getprevcon_raw(char **context);
int getpidcon(pid_t pid, char
    **context);
int getpidcon_raw(pid_t pid, char
    **context);
int getpidprevcon(pid_t pid, char
    **context);
int getpidprevcon_raw(pid_t pid, char
    **context);
int getpeercon(int fd, char
    **context);
int getpeercon_raw(int fd, char
    **context);
void freecon(char *con);
void freeconary(char **con);
int setcon(const char *context);
int setcon_raw(const char *context);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>getcon</b>()</dt> 
<dd>retrieves the context of the current process, which must be free'd with <b>freecon</b>().  </dd> 
<dt><b>getprevcon</b>()</dt> 
<dd>same as getcon but gets the context before the last exec.  </dd> 
<dt><b>getpidcon</b>()</dt> 
<dd>returns the process context for the specified PID, which must be free'd with <b>freecon</b>().  </dd> 
<dt><b>getpidprevcon</b>()</dt> 
<dd>returns the process context before the last exec for the specified PID, which must be free'd with <b>freecon</b>().  </dd> 
<dt><b>getpeercon</b>()</dt> 
<dd>retrieves the context of the peer socket, which must be free'd with <b>freecon</b>().  </dd> 
<dt><b>freecon</b>()</dt> 
<dd>frees the memory allocated for a security context. <p>If <i>con</i> is NULL, no operation is performed.</p>  </dd> 
<dt><b>freeconary</b>()</dt> 
<dd>frees the memory allocated for a context array. <p>If <i>con</i> is NULL, no operation is performed.</p>  </dd> 
<dt><b>setcon</b>()</dt> 
<dd>sets the current security context of the process to a new value. Note that use of this function requires that the entire application be trusted to maintain any desired separation between the old and new security contexts, unlike exec-based transitions performed via <b><a href="/docs/linux/man/3-setexeccon/">setexeccon</a></b>(3). When possible, decompose your application and use <b><a href="/docs/linux/man/3-setexeccon/">setexeccon</a></b>(3) and <b>execve</b>(3) instead. <p>Since access to file descriptors is revalidated upon use by SELinux, the new context must be explicitly authorized in the policy to use the descriptors opened by the old context if that is desired. Otherwise, attempts by the process to use any existing descriptors (including <i>stdin</i>, <i>stdout</i>, and <i>stderr</i>) after performing the <b>setcon</b>() will fail.</p> <p>A multi-threaded application can perform a <b>setcon</b>() prior to creating any child threads, in which case all of the child threads will inherit the new context. However, prior to Linux 2.6.28, <b>setcon</b>() would fail if there are any other threads running in the same process since this would yield an inconsistency among the security contexts of threads sharing the same memory space. Since Linux 2.6.28, <b>setcon</b>() is permitted for threads within a multi-threaded process if the new security context is bounded by the old security context, where the bounded relation is defined through typebounds statements in the policy and guarantees that the new security context has a subset of the permissions of the old security context.</p> <p>If the process was being ptraced at the time of the <b>setcon</b>() operation, ptrace permission will be revalidated against the new context and the <b>setcon</b>() will fail if it is not allowed by policy.</p>  </dd> 
<dt><b>*_raw</b>(),</dt> 
<dd><b>getcon_raw</b>(), <b>getprevcon_raw</b>(), <b>getpidcon_raw</b>(), <b>getpidprevcon_raw</b>(), <b>getpeercon_raw</b>(), and <b>setcon_raw</b>() behave identically to their non-raw counterparts but do not perform context translation.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error -1 is returned with errno set. On success 0 is returned.</p>
 <h2>NOTES</h2>
<p>The retrieval functions might return success and set <i>*context</i> to NULL if and only if SELinux is not enabled.</p>
<p>Querying a foreign process via its PID, e.g., <b>getpidcon</b>() or <b>getpidprevcon</b>(), is inherently racy and therefore should never be relied upon for security purposes.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-setexeccon/">setexeccon</a></b>(3)</p>
