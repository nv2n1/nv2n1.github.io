---
title: "rpc_svc_calls(3)"
name: "rpc_svc_calls"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_svc_calls/"
description: "svc_dg_enablecache, svc_exit, svc_fdset, svc_freeargs, svc_getargs, svc_getreq_common, svc_getreq_poll, svc_getreqset, svc_getrpccaller, svc_pollset, svc_run, svc_sendreply – library routines for RPC servers"
---

<p><code>svc_dg_enablecache</code>, <code>svc_exit</code>, <code>svc_fdset</code>, <code>svc_freeargs</code>, <code>svc_getargs</code>, <code>svc_getreq_common</code>, <code>svc_getreq_poll</code>, <code>svc_getreqset</code>, <code>svc_getrpccaller</code>, <code>svc_pollset</code>, <code>svc_run</code>, <code>svc_sendreply</code> – library routines for RPC servers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
int
svc_dg_enablecache(SVCXPRT *xprt, const unsigned cache_size);
void
svc_exit(void);
bool_t
svc_freeargs(const SVCXPRT *xprt, const xdrproc_t inproc, caddr_t in);
bool_t
svc_getargs(const SVCXPRT *xprt, const xdrproc_t inproc, caddr_t in);
void
svc_getreq_common(const int fd);
void
svc_getreq_poll(struct pollfd *pfdp, const int pollretval);
void
svc_getreqset(fd_set * rdfds);
struct netbuf *
svc_getrpccaller(const SVCXPRT *xprt);
struct cmsgcred *
__svc_getcallercreds(const SVCXPRT *xprt);
struct pollfd svc_pollset[FD_SETSIZE];
void
svc_run(void);
bool_t
svc_sendreply(SVCXPRT *xprt, xdrproc_t outproc, char *out);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are part of the RPC library which allows C language programs to make procedure calls on other machines across the network.</p>
<p>These routines are associated with the server side of the RPC mechanism. Some of them are called by the server side dispatch function, while others (such as <code>svc_run</code>()) are called when the server is initiated.</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>SVCXPRT</var> data structure.</p>
<dl> 
<dt><code>svc_dg_enablecache</code>()</dt> 
<dd>This function allocates a duplicate request cache for the service endpoint <var>xprt</var>, large enough to hold <var>cache_size</var> entries. Once enabled, there is no way to disable caching. This routine returns 0 if space necessary for a cache of the given size was successfully allocated, and 1 otherwise.</dd> 
<dt><code>svc_exit</code>()</dt> 
<dd>This function, when called by any of the RPC server procedure or otherwise, causes <code>svc_run</code>() to return. <p>As currently implemented, <code>svc_exit</code>() zeroes the <var>svc_fdset</var> global variable. If RPC server activity is to be resumed, services must be reregistered with the RPC library either through one of the rpc_svc_create(3) functions, or using <code>xprt_register</code>(). The <code>svc_exit</code>() function has global scope and ends all RPC server activity.</p> </dd> 
<dt><var>fd_set</var> <var>svc_fdset</var></dt> 
<dd>A global variable reflecting the RPC server's read file descriptor bit mask; it is suitable as an argument to the <a href="/docs/linux/man/2-select/">select</a>(2) system call. This is only of interest if service implementors do not call <code>svc_run</code>(), but rather do their own asynchronous event processing. This variable is read-only (do not pass its address to <a href="/docs/linux/man/2-select/">select</a>(2)!), yet it may change after calls to <code>svc_getreqset</code>() or any creation routines.</dd> 
<dt><code>svc_freeargs</code>()</dt> 
<dd>A function macro that frees any data allocated by the RPC/XDR system when it decoded the arguments to a service procedure using <code>svc_getargs</code>(). This routine returns <code>TRUE</code> if the results were successfully freed, and <code>FALSE</code> otherwise.</dd> 
<dt><code>svc_getargs</code>()</dt> 
<dd>A function macro that decodes the arguments of an RPC request associated with the RPC service transport handle <var>xprt</var>. The <var>in</var> argument is the address where the arguments will be placed; <var>inproc</var> is the XDR routine used to decode the arguments. This routine returns <code>TRUE</code> if decoding succeeds, and <code>FALSE</code> otherwise.</dd> 
<dt><code>svc_getreq_common</code>()</dt> 
<dd>This routine is called to handle a request on the given file descriptor.</dd> 
<dt><code>svc_getreq_poll</code>()</dt> 
<dd>This routine is only of interest if a service implementor does not call <code>svc_run</code>(), but instead implements custom asynchronous event processing. It is called when <a href="/docs/linux/man/2-poll/">poll</a>(2) has determined that an RPC request has arrived on some RPC file descriptors; <var>pollretval</var> is the return value from <a href="/docs/linux/man/2-poll/">poll</a>(2) and <var>pfdp</var> is the array of <var>pollfd</var> structures on which the <a href="/docs/linux/man/2-poll/">poll</a>(2) was done. It is assumed to be an array large enough to contain the maximal number of descriptors allowed.</dd> 
<dt><code>svc_getreqset</code>()</dt> 
<dd>This routine is only of interest if a service implementor does not call <code>svc_run</code>(), but instead implements custom asynchronous event processing. It is called when <a href="/docs/linux/man/2-poll/">poll</a>(2) has determined that an RPC request has arrived on some RPC file descriptors; <var>rdfds</var> is the resultant read file descriptor bit mask. The routine returns when all file descriptors associated with the value of <var>rdfds</var> have been serviced.</dd> 
<dt><code>svc_getrpccaller</code>()</dt> 
<dd>The approved way of getting the network address of the caller of a procedure associated with the RPC service transport handle <var>xprt</var>.</dd> 
<dt><code>__svc_getcallercreds</code>()</dt> 
<dd><i>Warning</i>: this macro is specific to FreeBSD and thus not portable. This macro returns a pointer to a <var>cmsgcred</var> structure, defined in <code>&lt;sys/socket.h&gt;</code>, identifying the calling client. This only works if the client is calling the server over an <code>AF_LOCAL</code> socket.</dd> 
<dt><var>struct pollfd</var> <var>svc_pollset[FD_SETSIZE]</var>;</dt> 
<dd><var>svc_pollset</var> is an array of <var>pollfd</var> structures derived from <var>svc_fdset[]</var>. It is suitable as an argument to the <a href="/docs/linux/man/2-poll/">poll</a>(2) system call. The derivation of <var>svc_pollset</var> from <var>svc_fdset</var> is made in the current implementation in <code>svc_run</code>(). Service implementors who do not call <code>svc_run</code>() and who wish to use this array must perform this derivation themselves.</dd> 
<dt><code>svc_run</code>()</dt> 
<dd>This routine never returns. It waits for RPC requests to arrive, and calls the appropriate service procedure using <code>svc_getreq_poll</code>() when one arrives. This procedure is usually waiting for the <a href="/docs/linux/man/2-poll/">poll</a>(2) system call to return.</dd> 
<dt><code>svc_sendreply</code>()</dt> 
<dd>Called by an RPC service's dispatch routine to send the results of a remote procedure call. The <var>xprt</var> argument is the request's associated transport handle; <var>outproc</var> is the XDR routine which is used to encode the results; and <var>out</var> is the address of the results. This routine returns <code>TRUE</code> if it succeeds, <code>FALSE</code> otherwise.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-poll/">poll</a>(2), <a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpc_svc_create(3), rpc_svc_err(3), rpc_svc_reg(3)</p>
