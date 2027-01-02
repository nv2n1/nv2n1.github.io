---
title: "rpcbind(3)"
name: "rpcbind"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpcbind/"
description: "rpcb_getmaps, rpcb_getaddr, rpcb_gettime, rpcb_rmtcall, rpcb_set, rpcb_unset – library routines for RPC bind service"
---

<p><code>rpcb_getmaps</code>, <code>rpcb_getaddr</code>, <code>rpcb_gettime</code>, <code>rpcb_rmtcall</code>, <code>rpcb_set</code>, <code>rpcb_unset</code> – library routines for RPC bind service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
rpcblist *
rpcb_getmaps(const struct netconfig *netconf, const char *host);
bool_t
rpcb_getaddr(const rpcprog_t prognum, const rpcvers_t versnum, const struct netconfig *netconf, struct netbuf *svcaddr, const char *host);
bool_t
rpcb_gettime(const char *host, time_t * timep);
enum clnt_stat
rpcb_rmtcall(const struct netconfig *netconf, const char *host, const rpcprog_t prognum, const rpcvers_t versnum, const rpcproc_t procnum, const xdrproc_t inproc, const caddr_t in, const xdrproc_t outproc, const caddr_t out, const struct timeval tout, const struct netbuf *svcaddr);
bool_t
rpcb_set(const rpcprog_t prognum, const rpcvers_t versnum, const struct netconfig *netconf, const struct netbuf *svcaddr);
bool_t
rpcb_unset(const rpcprog_t prognum, const rpcvers_t versnum, const struct netconfig *netconf);</code></pre><h2>DESCRIPTION</h2>
<p>These routines allow client C programs to make procedure calls to the RPC binder service. (see <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)) maintains a list of mappings between programs and their universal addresses.</p> <h2>Routines</h2>
<dl> 
<dt><code>rpcb_getmaps</code>()</dt> 
<dd>An interface to the rpcbind service, which returns a list of the current RPC program-to-address mappings on <var>host</var>. It uses the transport specified through <var>netconf</var> to contact the remote rpcbind service on <var>host</var>. This routine will return <code>NULL</code>, if the remote rpcbind could not be contacted.</dd> 
<dt><code>rpcb_getaddr</code>()</dt> 
<dd>An interface to the rpcbind service, which finds the address of the service on <var>host</var> that is registered with program number <var>prognum</var>, version <var>versnum</var>, and speaks the transport protocol associated with <var>netconf</var>. The address found is returned in <var>svcaddr</var>. The <var>svcaddr</var> argument should be preallocated. This routine returns <code>TRUE</code> if it succeeds. A return value of <code>FALSE</code> means that the mapping does not exist or that the RPC system failed to contact the remote rpcbind service. In the latter case, the global variable <var>rpc_createerr</var> (see rpc_clnt_create(3)) contains the RPC status.</dd> 
<dt><code>rpcb_gettime</code>()</dt> 
<dd>This routine returns the time on <var>host</var> in <var>timep</var>. If <var>host</var> is <code>NULL</code>, <code>rpcb_gettime</code>() returns the time on its own machine. This routine returns <code>TRUE</code> if it succeeds, <code>FALSE</code> if it fails. The <code>rpcb_gettime</code>() function can be used to synchronize the time between the client and the remote server.</dd> 
<dt><code>rpcb_rmtcall</code>()</dt> 
<dd>An interface to the rpcbind service, which instructs rpcbind on <var>host</var> to make an RPC call on your behalf to a procedure on that host. The <code>netconfig</code>() structure should correspond to a connectionless transport. The <var>svcaddr</var> argument will be modified to the server's address if the procedure succeeds (see <code>rpc_call</code>() and <code>clnt_call</code>() in rpc_clnt_calls(3) for the definitions of other arguments). <p>This procedure should normally be used for a “ping” and nothing else. This routine allows programs to do lookup and call, all in one step.</p> <p>Note: Even if the server is not running <code>rpcb_rmtcall</code>() does not return any error messages to the caller. In such a case, the caller times out.</p> <p>Note: <code>rpcb_rmtcall</code>() is only available for connectionless transports.</p> </dd> 
<dt><code>rpcb_set</code>()</dt> 
<dd>An interface to the rpcbind service, which establishes a mapping between the triple [<var>prognum</var>, <var>versnum</var>, <var>netconf-&gt;nc_netid</var>] and <var>svcaddr</var> on the machine's rpcbind service. The value of <var>nc_netid</var> must correspond to a network identifier that is defined by the netconfig database. This routine returns <code>TRUE</code> if it succeeds, <code>FALSE</code> otherwise. (See also <code>svc_reg</code>() in rpc_svc_calls(3).) If there already exists such an entry with rpcbind, <code>rpcb_set</code>() will fail.</dd> 
<dt><code>rpcb_unset</code>()</dt> 
<dd>An interface to the rpcbind service, which destroys the mapping between the triple [<var>prognum</var>, <var>versnum</var>, <var>netconf-&gt;nc_netid</var>] and the address on the machine's rpcbind service. If <var>netconf</var> is <code>NULL</code>, <code>rpcb_unset</code>() destroys all mapping between the triple [<var>prognum</var>, <var>versnum</var>, all-transports] and the addresses on the machine's rpcbind service. This routine returns <code>TRUE</code> if it succeeds, <code>FALSE</code> otherwise. Only the owner of the service or the super-user can destroy the mapping. (See also <code>svc_unreg</code>() in rpc_svc_calls(3).)</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>ENVIRONMENT</h2>
<p>If RPCB_V2FIRST is defined, rpcbind protocol version tryout algorithm changes from v4,v2,v3 to v2,v4,v3.</p> <h2>SEE ALSO</h2>
<p>rpc_clnt_calls(3), rpc_svc_calls(3), <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8), <a href="/docs/linux/man/8-rpcinfo/">rpcinfo</a>(8)</p>
