---
title: "rpc_svc_reg(3)"
name: "rpc_svc_reg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_svc_reg/"
description: "rpc_svc_reg, rpc_reg, svc_reg, svc_unreg, svc_auth_reg, xprt_register, xprt_unregister – library routines for registering servers"
---

<p><code>rpc_svc_reg</code>, <code>rpc_reg</code>, <code>svc_reg</code>, <code>svc_unreg</code>, <code>svc_auth_reg</code>, <code>xprt_register</code>, <code>xprt_unregister</code> – library routines for registering servers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
int
rpc_reg(rpcprog_t prognum, rpcvers_t versnum, rpcproc_t procnum, char *(*procname)(), xdrproc_t inproc, xdrproc_t outproc, char *nettype);
bool_t
svc_reg(SVCXPRT *xprt, const rpcprog_t prognum, const rpcvers_t versnum, void (*dispatch)(struct svc_req *, SVCXPRT *), const struct netconfig *netconf);
void
svc_unreg(const rpcprog_t prognum, const rpcvers_t versnum);
int
svc_auth_reg(int cred_flavor, enum auth_stat (*handler)(struct svc_req *, struct rpc_msg *));
void
xprt_register(SVCXPRT *xprt);
void
xprt_unregister(SVCXPRT *xprt);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are a part of the RPC library which allows the RPC servers to register themselves with rpcbind (see <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)), and associate the given program and version number with the dispatch function. When the RPC server receives a RPC request, the library invokes the dispatch routine with the appropriate arguments.</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>SVCXPRT</var> data structure.</p>
<dl> 
<dt><code>rpc_reg</code>()</dt> 
<dd>Register program <var>prognum</var>, procedure <var>procname</var>, and version <var>versnum</var> with the RPC service package. If a request arrives for program <var>prognum</var>, version <var>versnum</var>, and procedure <var>procnum</var>, <var>procname</var> is called with a pointer to its argument(s); <var>procname</var> should return a pointer to its static result(s); <var>inproc</var> is the XDR function used to decode the arguments while <var>outproc</var> is the XDR function used to encode the results. Procedures are registered on all available transports of the class <var>nettype</var>. See <a href="/docs/linux/man/3-rpc/">rpc</a>(3). This routine returns 0 if the registration succeeded, -1 otherwise.</dd> 
<dt><code>svc_reg</code>()</dt> 
<dd>Associates <var>prognum</var> and <var>versnum</var> with the service dispatch procedure, <var>dispatch</var>. If <var>netconf</var> is <code>NULL</code>, the service is not registered with the <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8) service. If <var>netconf</var> is non-zero, then a mapping of the triple [<var>prognum</var>, <var>versnum</var>, <var>netconf-&gt;nc_netid</var>] to <var>xprt-&gt;xp_ltaddr</var> is established with the local rpcbind service. <p>The <code>svc_reg</code>() routine returns 1 if it succeeds, and 0 otherwise.</p> </dd> 
<dt><code>svc_unreg</code>()</dt> 
<dd>Remove from the rpcbind service, all mappings of the triple [<var>prognum</var>, <var>versnum</var>, all-transports] to network address and all mappings within the RPC service package of the double [<var>prognum</var>, <var>versnum</var>] to dispatch routines.</dd> 
<dt><code>svc_auth_reg</code>()</dt> 
<dd>Registers the service authentication routine <var>handler</var> with the dispatch mechanism so that it can be invoked to authenticate RPC requests received with authentication type <var>cred_flavor</var>. This interface allows developers to add new authentication types to their RPC applications without needing to modify the libraries. Service implementors usually do not need this routine. <p>Typical service application would call <code>svc_auth_reg</code>() after registering the service and prior to calling <code>svc_run</code>(). When needed to process an RPC credential of type <var>cred_flavor</var>, the <var>handler</var> procedure will be called with two arguments, <var>struct svc_req *rqst</var> and <var>struct rpc_msg *msg</var>, and is expected to return a valid <var>enum auth_stat</var> value. There is no provision to change or delete an authentication handler once registered.</p> <p>The <code>svc_auth_reg</code>() routine returns 0 if the registration is successful, 1 if <var>cred_flavor</var> already has an authentication handler registered for it, and -1 otherwise.</p> </dd> 
<dt><code>xprt_register</code>()</dt> 
<dd>After RPC service transport handle <var>xprt</var> is created, it is registered with the RPC service package. This routine modifies the global variable <var>svc_fdset</var> (see rpc_svc_calls(3)). Service implementors usually do not need this routine.</dd> 
<dt><code>xprt_unregister</code>()</dt> 
<dd>Before an RPC service transport handle <var>xprt</var> is destroyed, it unregisters itself with the RPC service package. This routine modifies the global variable <var>svc_fdset</var> (see rpc_svc_calls(3)). Service implementors usually do not need this routine.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-select/">select</a>(2), <a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpcbind(3), rpc_svc_calls(3), rpc_svc_create(3), rpc_svc_err(3), <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)</p>
