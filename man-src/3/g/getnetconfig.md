---
title: "getnetconfig(3)"
name: "getnetconfig"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnetconfig/"
description: "getnetconfig, setnetconfig, endnetconfig, getnetconfigent, freenetconfigent, nc_perror, nc_sperror – get network configuration database entry"
---

<p><code>getnetconfig</code>, <code>setnetconfig</code>, <code>endnetconfig</code>, <code>getnetconfigent</code>, <code>freenetconfigent</code>, <code>nc_perror</code>, <code>nc_sperror</code> – get network configuration database entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netconfig.h&gt;
struct netconfig *
getnetconfig(void *handlep);
void *
setnetconfig(void);
int
endnetconfig(void *handlep);
struct netconfig *
getnetconfigent(const char *netid);
void
freenetconfigent(struct netconfig *netconfigp);
void
nc_perror(const char *msg);
char *
nc_sperror(void);</code></pre><h2>DESCRIPTION</h2>
<p>The library routines described on this page provide the application access to the system network configuration database, /etc/netconfig. The <code>getnetconfig</code>() function returns a pointer to the current entry in the netconfig database, formatted as a <var>struct netconfig</var>. Successive calls will return successive netconfig entries in the netconfig database. The <code>getnetconfig</code>() function can be used to search the entire netconfig file. The <code>getnetconfig</code>() function returns <code>NULL</code> at the end of the file. The <var>handlep</var> argument is the handle obtained through <code>setnetconfig</code>().</p>
<p>A call to <code>setnetconfig</code>() has the effect of “binding” to or “rewinding” the netconfig database. The <code>setnetconfig</code>() function must be called before the first call to <code>getnetconfig</code>() and may be called at any other time. The <code>setnetconfig</code>() function need not be called before a call to <code>getnetconfigent</code>(). The <code>setnetconfig</code>() function returns a unique handle to be used by <code>getnetconfig</code>().</p>
<p>The <code>endnetconfig</code>() function should be called when processing is complete to release resources for reuse. The <var>handlep</var> argument is the handle obtained through <code>setnetconfig</code>(). Programmers should be aware, however, that the last call to <code>endnetconfig</code>() frees all memory allocated by <code>getnetconfig</code>() for the <var>struct netconfig</var> data structure. The <code>endnetconfig</code>() function may not be called before <code>setnetconfig</code>().</p>
<p>The <code>getnetconfigent</code>() function returns a pointer to the netconfig structure corresponding to <var>netid</var>. It returns <code>NULL</code> if <var>netid</var> is invalid (that is, does not name an entry in the netconfig database).</p>
<p>The <code>freenetconfigent</code>() function frees the netconfig structure pointed to by <var>netconfigp</var> (previously returned by <code>getnetconfigent</code>()).</p>
<p>The <code>nc_perror</code>() function prints a message to the standard error indicating why any of the above routines failed. The message is prepended with the string <var>msg</var> and a colon. A newline character is appended at the end of the message.</p>
<p>The <code>nc_sperror</code>() function is similar to <code>nc_perror</code>() but instead of sending the message to the standard error, will return a pointer to a string that contains the error message.</p>
<p>The <code>nc_perror</code>() and <code>nc_sperror</code>() functions can also be used with the <code>NETPATH</code> access routines defined in getnetpath(3).</p> <h2>RETURN VALUES</h2>
<p>The <code>setnetconfig</code>() function returns a unique handle to be used by <code>getnetconfig</code>(). In the case of an error, <code>setnetconfig</code>() returns <code>NULL</code> and <code>nc_perror</code>() or <code>nc_sperror</code>() can be used to print the reason for failure.</p>
<p>The <code>getnetconfig</code>() function returns a pointer to the current entry in the netconfig database, formatted as a <var>struct netconfig</var>. The <code>getnetconfig</code>() function returns <code>NULL</code> at the end of the file, or upon failure.</p>
<p>The <code>endnetconfig</code>() function returns 0 on success and -1 on failure (for example, if <code>setnetconfig</code>() was not called previously).</p>
<p>On success, <code>getnetconfigent</code>() returns a pointer to the <var>struct netconfig</var> structure corresponding to <var>netid</var>; otherwise it returns <code>NULL</code>.</p>
<p>The <code>nc_sperror</code>() function returns a pointer to a buffer which contains the error message string. This buffer is overwritten on each call. In multithreaded applications, this buffer is implemented as thread-specific data.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/netconfig</dt> <dd style="width: auto;"> </dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p>getnetpath(3), <a href="/docs/linux/man/5-netconfig/">netconfig</a>(5)</p>
