---
title: "getnetpath(3)"
name: "getnetpath"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnetpath/"
description: "getnetpath, setnetpath, endnetpath – get /etc/netconfig entry corresponding to NETPATH component"
---

<p><code>getnetpath</code>, <code>setnetpath</code>, <code>endnetpath</code> – get /etc/netconfig entry corresponding to <code>NETPATH</code> component</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netconfig.h&gt;
struct netconfig *
getnetpath(void *handlep);
void *
setnetpath(void);
int
endnetpath(void *handlep);</code></pre><h2>DESCRIPTION</h2>
<p>The routines described in this page provide the application access to the system network configuration database, /etc/netconfig, as it is “filtered” by the <code>NETPATH</code> environment variable (see <a href="/docs/linux/man/7-environ/">environ</a>(7)). See getnetconfig(3) for other routines that also access the network configuration database directly. The <code>NETPATH</code> variable is a list of colon-separated network identifiers.</p>
<p>The <code>getnetpath</code>() function returns a pointer to the netconfig database entry corresponding to the first valid <code>NETPATH</code> component. The netconfig entry is formatted as a <var>struct netconfig</var>. On each subsequent call, <code>getnetpath</code>() returns a pointer to the netconfig entry that corresponds to the next valid <code>NETPATH</code> component. The <code>getnetpath</code>() function can thus be used to search the netconfig database for all networks included in the <code>NETPATH</code> variable. When <code>NETPATH</code> has been exhausted, <code>getnetpath</code>() returns <code>NULL</code>.</p>
<p>A call to <code>setnetpath</code>() “binds” to or “rewinds” <code>NETPATH</code>. The <code>setnetpath</code>() function must be called before the first call to <code>getnetpath</code>() and may be called at any other time. It returns a handle that is used by <code>getnetpath</code>().</p>
<p>The <code>getnetpath</code>() function silently ignores invalid <code>NETPATH</code> components. A <code>NETPATH</code> component is invalid if there is no corresponding entry in the netconfig database.</p>
<p>If the <code>NETPATH</code> variable is unset, <code>getnetpath</code>() behaves as if <code>NETPATH</code> were set to the sequence of “default” or “visible” networks in the netconfig database, in the order in which they are listed.</p>
<p>The <code>endnetpath</code>() function may be called to “unbind” from <code>NETPATH</code> when processing is complete, releasing resources for reuse. Programmers should be aware, however, that <code>endnetpath</code>() frees all memory allocated by <code>getnetpath</code>() for the struct netconfig data structure.</p> <h2>RETURN VALUES</h2>
<p>The <code>setnetpath</code>() function returns a handle that is used by <code>getnetpath</code>(). In case of an error, <code>setnetpath</code>() returns <code>NULL</code>.</p>
<p>The <code>endnetpath</code>() function returns 0 on success and -1 on failure (for example, if <code>setnetpath</code>() was not called previously). The <code>nc_perror</code>() or <code>nc_sperror</code>() function can be used to print out the reason for failure. See getnetconfig(3).</p>
<p>When first called, <code>getnetpath</code>() returns a pointer to the netconfig database entry corresponding to the first valid <code>NETPATH</code> component. When <code>NETPATH</code> has been exhausted, <code>getnetpath</code>() returns <code>NULL</code>.</p> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p>getnetconfig(3), <a href="/docs/linux/man/5-netconfig/">netconfig</a>(5), <a href="/docs/linux/man/7-environ/">environ</a>(7)</p>
