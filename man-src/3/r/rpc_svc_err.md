---
title: "rpc_svc_err(3)"
name: "rpc_svc_err"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_svc_err/"
description: "rpc_svc_err, svcerr_auth, svcerr_decode, svcerr_noproc, svcerr_noprog, svcerr_progvers, svcerr_systemerr, svcerr_weakauth – library routines for server side remote procedure call errors"
---

<p><code>rpc_svc_err</code>, <code>svcerr_auth</code>, <code>svcerr_decode</code>, <code>svcerr_noproc</code>, <code>svcerr_noprog</code>, <code>svcerr_progvers</code>, <code>svcerr_systemerr</code>, <code>svcerr_weakauth</code> – library routines for server side remote procedure call errors</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
void
svcerr_auth(SVCXPRT *xprt, enum auth_stat why);
void
svcerr_decode(SVCXPRT *xprt);
void
svcerr_noproc(SVCXPRT *xprt);
void
svcerr_noprog(SVCXPRT *xprt);
void
svcerr_progvers(SVCXPRT *xprt, rpcvers_t low_vers, rpcvers_t high_vers);
void
svcerr_systemerr(SVCXPRT *xprt);
void
svcerr_weakauth(SVCXPRT *xprt);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are part of the RPC library which allows C language programs to make procedure calls on other machines across the network.</p>
<p>These routines can be called by the server side dispatch function if there is any error in the transaction with the client.</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>SVCXPRT</var> data structure.</p>
<dl> 
<dt><code>svcerr_auth</code>()</dt> 
<dd>Called by a service dispatch routine that refuses to perform a remote procedure call due to an authentication error.</dd> 
<dt><code>svcerr_decode</code>()</dt> 
<dd>Called by a service dispatch routine that cannot successfully decode the remote arguments (see <code>svc_getargs</code>() in rpc_svc_reg(3)).</dd> 
<dt><code>svcerr_noproc</code>()</dt> 
<dd>Called by a service dispatch routine that does not implement the procedure number that the caller requests.</dd> 
<dt><code>svcerr_noprog</code>()</dt> 
<dd>Called when the desired program is not registered with the RPC package. Service implementors usually do not need this routine.</dd> 
<dt><code>svcerr_progvers</code>()</dt> 
<dd>Called when the desired version of a program is not registered with the RPC package. The <var>low_vers</var> argument is the lowest version number, and <var>high_vers</var> is the highest version number. Service implementors usually do not need this routine.</dd> 
<dt><code>svcerr_systemerr</code>()</dt> 
<dd>Called by a service dispatch routine when it detects a system error not covered by any particular protocol. For example, if a service can no longer allocate storage, it may call this routine.</dd> 
<dt><code>svcerr_weakauth</code>()</dt> 
<dd>Called by a service dispatch routine that refuses to perform a remote procedure call due to insufficient (but correct) authentication arguments. The routine calls <code>svcerr_auth</code>(<var>xprt</var>, <var>AUTH_TOOWEAK</var>).</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpc_svc_calls(3), rpc_svc_create(3), rpc_svc_reg(3)</p>
