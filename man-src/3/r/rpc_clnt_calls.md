---
title: "rpc_clnt_calls(3)"
name: "rpc_clnt_calls"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_clnt_calls/"
description: "rpc_clnt_calls, clnt_call, clnt_freeres, clnt_geterr, clnt_perrno, clnt_perror, clnt_sperrno, clnt_sperror, rpc_broadcast, rpc_broadcast_exp, rpc_call – library routines for client side calls"
---

<p><code>rpc_clnt_calls</code>, <code>clnt_call</code>, <code>clnt_freeres</code>, <code>clnt_geterr</code>, <code>clnt_perrno</code>, <code>clnt_perror</code>, <code>clnt_sperrno</code>, <code>clnt_sperror</code>, <code>rpc_broadcast</code>, <code>rpc_broadcast_exp</code>, <code>rpc_call</code> – library routines for client side calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
enum clnt_stat
clnt_call(CLIENT *clnt, const rpcproc_t procnum, const xdrproc_t inproc, const caddr_t in, const xdrproc_t outproc, caddr_t out, const struct timeval tout);
bool_t
clnt_freeres(CLIENT *clnt, const xdrproc_t outproc, caddr_t out);
void
clnt_geterr(const CLIENT * clnt, struct rpc_err * errp);
void
clnt_perrno(const enum clnt_stat stat);
void
clnt_perror(CLIENT *clnt, const char *s);
char *
clnt_sperrno(const enum clnt_stat stat);
char *
clnt_sperror(CLIENT *clnt, const char * s);
enum clnt_stat
rpc_broadcast(const rpcprog_t prognum, const rpcvers_t versnum, const rpcproc_t procnum, const xdrproc_t inproc, const caddr_t in, const xdrproc_t outproc, caddr_t out, const resultproc_t eachresult, const char *nettype);
enum clnt_stat
rpc_broadcast_exp(const rpcprog_t prognum, const rpcvers_t versnum, const rpcproc_t procnum, const xdrproc_t xargs, caddr_t argsp, const xdrproc_t xresults, caddr_t resultsp, const resultproc_t eachresult, const int inittime, const int waittime, const char * nettype);
enum clnt_stat
rpc_call(const char *host, const rpcprog_t prognum, const rpcvers_t versnum, const rpcproc_t procnum, const xdrproc_t inproc, const char *in, const xdrproc_t outproc, char *out, const char *nettype);</code></pre><h2>DESCRIPTION</h2>
<p>RPC library routines allow C language programs to make procedure calls on other machines across the network. First, the client calls a procedure to send a request to the server. Upon receipt of the request, the server calls a dispatch routine to perform the requested service, and then sends back a reply.</p>
<p>The <code>clnt_call</code>(), <code>rpc_call</code>(), and <code>rpc_broadcast</code>() routines handle the client side of the procedure call. The remaining routines deal with error handling in the case of errors.</p>
<p>Some of the routines take a <var>CLIENT</var> handle as one of the arguments. A <var>CLIENT</var> handle can be created by an RPC creation routine such as <code>clnt_create</code>() (see rpc_clnt_create(3)).</p>
<p>These routines are safe for use in multithreaded applications. <var>CLIENT</var> handles can be shared between threads, however in this implementation requests by different threads are serialized (that is, the first request will receive its results before the second request is sent).</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>CLIENT</var> data structure.</p>
<dl> 
<dt><code>clnt_call</code>()</dt> 
<dd>A function macro that calls the remote procedure <var>procnum</var> associated with the client handle, <var>clnt</var>, which is obtained with an RPC client creation routine such as <code>clnt_create</code>() (see rpc_clnt_create(3)). The <var>inproc</var> argument is the XDR function used to encode the procedure's arguments, and <var>outproc</var> is the XDR function used to decode the procedure's results; <var>in</var> is the address of the procedure's argument(s), and <var>out</var> is the address of where to place the result(s). The <var>tout</var> argument is the time allowed for results to be returned, which is overridden by a time-out set explicitly through <code>clnt_control</code>(), see rpc_clnt_create(3). If the remote call succeeds, the status returned is <code>RPC_SUCCESS</code>, otherwise an appropriate status is returned.</dd> 
<dt><code>clnt_freeres</code>()</dt> 
<dd>A function macro that frees any data allocated by the RPC/XDR system when it decoded the results of an RPC call. The <var>out</var> argument is the address of the results, and <var>outproc</var> is the XDR routine describing the results. This routine returns 1 if the results were successfully freed, and 0 otherwise.</dd> 
<dt><code>clnt_geterr</code>()</dt> 
<dd>A function macro that copies the error structure out of the client handle to the structure at address <var>errp</var>.</dd> 
<dt><code>clnt_perrno</code>()</dt> 
<dd>Print a message to standard error corresponding to the condition indicated by <var>stat</var>. A newline is appended. Normally used after a procedure call fails for a routine for which a client handle is not needed, for instance <code>rpc_call</code>().</dd> 
<dt><code>clnt_perror</code>()</dt> 
<dd>Print a message to the standard error indicating why an RPC call failed; <var>clnt</var> is the handle used to do the call. The message is prepended with string <var>s</var> and a colon. A newline is appended. Normally used after a remote procedure call fails for a routine which requires a client handle, for instance <code>clnt_call</code>().</dd> 
<dt><code>clnt_sperrno</code>()</dt> 
<dd>Take the same arguments as <code>clnt_perrno</code>(), but instead of sending a message to the standard error indicating why an RPC call failed, return a pointer to a string which contains the message. The <code>clnt_sperrno</code>() function is normally used instead of <code>clnt_perrno</code>() when the program does not have a standard error (as a program running as a server quite likely does not), or if the programmer does not want the message to be output with <code>printf</code>() (see <a href="/docs/linux/man/3-printf/">printf</a>(3)), or if a message format different than that supported by <code>clnt_perrno</code>() is to be used. Note: unlike <code>clnt_sperror</code>() and <code>clnt_spcreateerror</code>() (see rpc_clnt_create(3)), <code>clnt_sperrno</code>() does not return pointer to static data so the result will not get overwritten on each call.</dd> 
<dt><code>clnt_sperror</code>()</dt> 
<dd>Like <code>clnt_perror</code>(), except that (like <code>clnt_sperrno</code>()) it returns a string instead of printing to standard error. However, <code>clnt_sperror</code>() does not append a newline at the end of the message. Warning: returns pointer to a buffer that is overwritten on each call.</dd> 
<dt><code>rpc_broadcast</code>()</dt> 
<dd>Like <code>rpc_call</code>(), except the call message is broadcast to all the connectionless transports specified by <var>nettype</var>. If <var>nettype</var> is <code>NULL</code>, it defaults to &quot;netpath&quot;. Each time it receives a response, this routine calls <code>eachresult</code>(), whose form is: <var>bool_t</var> <code>eachresult</code>(<var>caddr_t out</var>, <var>const struct netbuf * addr</var>, <var>const struct netconfig * netconf</var>) where <var>out</var> is the same as <var>out</var> passed to <code>rpc_broadcast</code>(), except that the remote procedure's output is decoded there; <var>addr</var> points to the address of the machine that sent the results, and <var>netconf</var> is the netconfig structure of the transport on which the remote server responded. If <code>eachresult</code>() returns 0, <code>rpc_broadcast</code>() waits for more replies; otherwise it returns with appropriate status. Warning: broadcast file descriptors are limited in size to the maximum transfer size of that transport. For Ethernet, this value is 1500 bytes. The <code>rpc_broadcast</code>() function uses <code>AUTH_SYS</code> credentials by default (see rpc_clnt_auth(3)).</dd> 
<dt><code>rpc_broadcast_exp</code>()</dt> 
<dd>Like <code>rpc_broadcast</code>(), except that the initial timeout, <var>inittime</var> and the maximum timeout, <var>waittime</var> are specified in milliseconds. The <var>inittime</var> argument is the initial time that <code>rpc_broadcast_exp</code>() waits before resending the request. After the first resend, the re-transmission interval increases exponentially until it exceeds <var>waittime</var>.</dd> 
<dt><code>rpc_call</code>()</dt> 
<dd>Call the remote procedure associated with <var>prognum</var>, <var>versnum</var>, and <var>procnum</var> on the machine, <var>host</var>. The <var>inproc</var> argument is used to encode the procedure's arguments, and <var>outproc</var> is used to decode the procedure's results; <var>in</var> is the address of the procedure's argument(s), and <var>out</var> is the address of where to place the result(s). The <var>nettype</var> argument can be any of the values listed on <a href="/docs/linux/man/3-rpc/">rpc</a>(3). This routine returns <code>RPC_SUCCESS</code> if it succeeds, or an appropriate status is returned. Use the <code>clnt_perrno</code>() routine to translate failure status into error messages. Warning: <code>rpc_call</code>() uses the first available transport belonging to the class <var>nettype</var>, on which it can create a connection. You do not have control of timeouts or authentication using this routine.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-printf/">printf</a>(3), <a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpc_clnt_auth(3), rpc_clnt_create(3)</p>
