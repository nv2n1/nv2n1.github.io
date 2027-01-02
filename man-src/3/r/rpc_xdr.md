---
title: "rpc_xdr(3)"
name: "rpc_xdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_xdr/"
description: "xdr_accepted_reply, xdr_authsys_parms, xdr_callhdr, xdr_callmsg, xdr_opaque_auth, xdr_rejected_reply, xdr_replymsg – XDR library routines for remote procedure calls"
---

<p><code>xdr_accepted_reply</code>, <code>xdr_authsys_parms</code>, <code>xdr_callhdr</code>, <code>xdr_callmsg</code>, <code>xdr_opaque_auth</code>, <code>xdr_rejected_reply</code>, <code>xdr_replymsg</code> – XDR library routines for remote procedure calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
bool_t
xdr_accepted_reply(XDR *xdrs, struct accepted_reply *ar);
bool_t
xdr_authsys_parms(XDR *xdrs, struct authsys_parms *aupp);
bool_t
xdr_callhdr(XDR *xdrs, struct rpc_msg *chdr);
bool_t
xdr_callmsg(XDR *xdrs, struct rpc_msg *cmsg);
bool_t
xdr_opaque_auth(XDR *xdrs, struct opaque_auth *ap);
bool_t
xdr_rejected_reply(XDR *xdrs, struct rejected_reply *rr);
bool_t
xdr_replymsg(XDR *xdrs, struct rpc_msg *rmsg);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used for describing the RPC messages in XDR language. They should normally be used by those who do not want to use the RPC package directly. These routines return <code>TRUE</code> if they succeed, <code>FALSE</code> otherwise.</p> <h2>Routines</h2>
<p>See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for the definition of the <var>XDR</var> data structure.</p>
<dl> 
<dt><code>xdr_accepted_reply</code>()</dt> 
<dd>Used to translate between RPC reply messages and their external representation. It includes the status of the RPC call in the XDR language format. In the case of success, it also includes the call results.</dd> 
<dt><code>xdr_authsys_parms</code>()</dt> 
<dd>Used for describing UNIX operating system credentials. It includes machine-name, uid, gid list, etc.</dd> 
<dt><code>xdr_callhdr</code>()</dt> 
<dd>Used for describing RPC call header messages. It encodes the static part of the call message header in the XDR language format. It includes information such as transaction ID, RPC version number, program and version number.</dd> 
<dt><code>xdr_callmsg</code>()</dt> 
<dd>Used for describing RPC call messages. This includes all the RPC call information such as transaction ID, RPC version number, program number, version number, authentication information, etc. This is normally used by servers to determine information about the client RPC call.</dd> 
<dt><code>xdr_opaque_auth</code>()</dt> 
<dd>Used for describing RPC opaque authentication information messages.</dd> 
<dt><code>xdr_rejected_reply</code>()</dt> 
<dd>Used for describing RPC reply messages. It encodes the rejected RPC message in the XDR language format. The message could be rejected either because of version number mis-match or because of authentication errors.</dd> 
<dt><code>xdr_replymsg</code>()</dt> 
<dd>Used for describing RPC reply messages. It translates between the RPC reply message and its external representation. This reply could be either an acceptance, rejection or <code>NULL</code>.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-xdr/">xdr</a>(3)</p>
