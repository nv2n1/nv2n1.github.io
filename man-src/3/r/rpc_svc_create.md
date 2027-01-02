---
title: "rpc_svc_create(3)"
name: "rpc_svc_create"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_svc_create/"
description: "rpc_svc_create, svc_control, svc_create, svc_destroy, svc_dg_create, svc_fd_create, svc_raw_create, svc_tli_create, svc_tp_create, svc_vc_create – library routines for the creation of server handles"
---

<p><code>rpc_svc_create</code>, <code>svc_control</code>, <code>svc_create</code>, <code>svc_destroy</code>, <code>svc_dg_create</code>, <code>svc_fd_create</code>, <code>svc_raw_create</code>, <code>svc_tli_create</code>, <code>svc_tp_create</code>, <code>svc_vc_create</code> – library routines for the creation of server handles</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
bool_t
svc_control(SVCXPRT *svc, const u_int req, void *info);
int
svc_create(void (*dispatch)(struct svc_req *, SVCXPRT *), const rpcprog_t prognum, const rpcvers_t versnum, const char *nettype);
SVCXPRT *
svc_dg_create(const int fildes, const u_int sendsz, const u_int recvsz);
void
svc_destroy(SVCXPRT *xprt);
SVCXPRT *
svc_fd_create(const int fildes, const u_int sendsz, const u_int recvsz);
SVCXPRT *
svc_raw_create(void);
SVCXPRT *
svc_tli_create(const int fildes, const struct netconfig *netconf, const struct t_bind *bindaddr, const u_int sendsz, const u_int recvsz);
SVCXPRT *
svc_tp_create(void (*dispatch)(struct svc_req *, SVCXPRT *), const rpcprog_t prognum, const rpcvers_t versnum, const struct netconfig *netconf);
SVCXPRT *
svc_vc_create(const int fildes, const u_int sendsz, const u_int recvsz);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are part of the RPC library which allows C language programs to make procedure calls on servers across the network. These routines deal with the creation of service handles. Once the handle is created, the server can be invoked by calling <code>svc_run</code>().</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>SVCXPRT</var> data structure.</p>
<dl> 
<dt><code>svc_control</code>()</dt> 
<dd>A function to change or retrieve various information about a service object. The <var>req</var> argument indicates the type of operation and <var>info</var> is a pointer to the information. The supported values of <var>req</var>, their argument types, and what they do are: <dl> 
<dt><code>SVCGET_VERSQUIET</code></dt> 
<dd>If a request is received for a program number served by this server but the version number is outside the range registered with the server, an <code>RPC_PROGVERSMISMATCH</code> error will normally be returned. The <var>info</var> argument should be a pointer to an integer. Upon successful completion of the <code>SVCGET_VERSQUIET</code> request, <var>*info</var> contains an integer which describes the server's current behavior: 0 indicates normal server behavior (that is, an <code>RPC_PROGVERSMISMATCH</code> error will be returned); 1 indicates that the out of range request will be silently ignored.</dd> 
<dt><code>SVCSET_VERSQUIET</code></dt> 
<dd>If a request is received for a program number served by this server but the version number is outside the range registered with the server, an <code>RPC_PROGVERSMISMATCH</code> error will normally be returned. It is sometimes desirable to change this behavior. The <var>info</var> argument should be a pointer to an integer which is either 0 (indicating normal server behavior - an <code>RPC_PROGVERSMISMATCH</code> error will be returned), or 1 (indicating that the out of range request should be silently ignored).</dd> </dl> </dd> 
<dt><code>svc_create</code>()</dt> 
<dd>The <code>svc_create</code>() function creates server handles for all the transports belonging to the class <var>nettype</var>. The <var>nettype</var> argument defines a class of transports which can be used for a particular application. The transports are tried in left to right order in <code>NETPATH</code> variable or in top to bottom order in the netconfig database. If <var>nettype</var> is <code>NULL</code>, it defaults to &quot;netpath&quot;. <p>The <code>svc_create</code>() function registers itself with the rpcbind service (see <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)). The <var>dispatch</var> function is called when there is a remote procedure call for the given <var>prognum</var> and <var>versnum</var>; this requires calling <code>svc_run</code>() (see <code>svc_run</code>() in rpc_svc_reg(3)). If <code>svc_create</code>() succeeds, it returns the number of server handles it created, otherwise it returns 0 and an error message is logged.</p> </dd> 
<dt><code>svc_destroy</code>()</dt> 
<dd>A function macro that destroys the RPC service handle <var>xprt</var>. Destruction usually involves deallocation of private data structures, including <var>xprt</var> itself. Use of <var>xprt</var> is undefined after calling this routine.</dd> 
<dt><code>svc_dg_create</code>()</dt> 
<dd>This routine creates a connectionless RPC service handle, and returns a pointer to it. This routine returns <code>NULL</code> if it fails, and an error message is logged. The <var>sendsz</var> and <var>recvsz</var> arguments are arguments used to specify the size of the buffers. If they are 0, suitable defaults are chosen. The file descriptor <var>fildes</var> should be open and bound. The server is not registered with <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8). <p>Warning: since connectionless-based RPC messages can only hold limited amount of encoded data, this transport cannot be used for procedures that take large arguments or return huge results.</p> </dd> 
<dt><code>svc_fd_create</code>()</dt> 
<dd>This routine creates a service on top of an open and bound file descriptor, and returns the handle to it. Typically, this descriptor is a connected file descriptor for a connection-oriented transport. The <var>sendsz</var> and <var>recvsz</var> arguments indicate sizes for the send and receive buffers. If they are 0, reasonable defaults are chosen. This routine returns <code>NULL</code> if it fails, and an error message is logged.</dd> 
<dt><code>svc_raw_create</code>()</dt> 
<dd>This routine creates an RPC service handle and returns a pointer to it. The transport is really a buffer within the process's address space, so the corresponding RPC client should live in the same address space; (see <code>clnt_raw_create</code>() in rpc_clnt_create(3)). This routine allows simulation of RPC and acquisition of RPC overheads (such as round trip times), without any kernel and networking interference. This routine returns <code>NULL</code> if it fails, and an error message is logged. <p>Note: <code>svc_run</code>() should not be called when the raw interface is being used.</p> </dd> 
<dt><code>svc_tli_create</code>()</dt> 
<dd>This routine creates an RPC server handle, and returns a pointer to it. The <var>fildes</var> argument is the file descriptor on which the service is listening. If <var>fildes</var> is <code>RPC_ANYFD</code>, it opens a file descriptor on the transport specified by <var>netconf</var>. If the file descriptor is unbound and <var>bindaddr</var> is not <code>NULL</code>, <var>fildes</var> is bound to the address specified by <var>bindaddr</var>, otherwise <var>fildes</var> is bound to a default address chosen by the transport. <p>Note: the <var>t_bind</var> structure comes from the TLI/XTI SysV interface, which NetBSD does not use. The structure is defined in <code>&lt;rpc/types.h&gt;</code> for compatibility as:</p> <pre>struct t_bind {
    struct netbuf addr;	/* network address, see rpc(3) */
    unsigned int  qlen;	/* queue length (for listen(2)) */
};</pre> <p>In the case where the default address is chosen, the number of outstanding connect requests is set to 8 for connection-oriented transports. The user may specify the size of the send and receive buffers with the arguments <var>sendsz</var> and <var>recvsz</var>; values of 0 choose suitable defaults. This routine returns <code>NULL</code> if it fails, and an error message is logged. The server is not registered with the <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8) service.</p> </dd> 
<dt><code>svc_tp_create</code>()</dt> 
<dd>The <code>svc_tp_create</code>() function creates a server handle for the network specified by <var>netconf</var>, and registers itself with the rpcbind service. The <var>dispatch</var> function is called when there is a remote procedure call for the given <var>prognum</var> and <var>versnum</var>; this requires calling <code>svc_run</code>(). The <code>svc_tp_create</code>() function returns the service handle if it succeeds, otherwise a <code>NULL</code> is returned and an error message is logged.</dd> 
<dt><code>svc_vc_create</code>()</dt> 
<dd>This routine creates a connection-oriented RPC service and returns a pointer to it. This routine returns <code>NULL</code> if it fails, and an error message is logged. The users may specify the size of the send and receive buffers with the arguments <var>sendsz</var> and <var>recvsz</var>; values of 0 choose suitable defaults. The file descriptor <var>fildes</var> should be open and bound. The server is not registered with the <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8) service.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpc_svc_calls(3), rpc_svc_err(3), rpc_svc_reg(3), <a href="/docs/linux/man/8-rpcbind/">rpcbind</a>(8)</p>
