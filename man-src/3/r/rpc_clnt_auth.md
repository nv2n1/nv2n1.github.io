---
title: "rpc_clnt_auth(3)"
name: "rpc_clnt_auth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_clnt_auth/"
description: "auth_destroy, authnone_create, authsys_create, authsys_create_default – library routines for client side remote procedure call authentication"
---

<p><code>auth_destroy</code>, <code>authnone_create</code>, <code>authsys_create</code>, <code>authsys_create_default</code> – library routines for client side remote procedure call authentication</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
void
auth_destroy(AUTH *auth);
AUTH *
authnone_create(void);
AUTH *
authsys_create(const char *host, const uid_t uid, const gid_t gid, const int len, const gid_t *aup_gids);
AUTH *
authsys_create_default(void);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are part of the RPC library that allows C language programs to make procedure calls on other machines across the network, with desired authentication.</p>
<p>These routines are normally called after creating the <var>CLIENT</var> handle. The <var>cl_auth</var> field of the <var>CLIENT</var> structure should be initialized by the <var>AUTH</var> structure returned by some of the following routines. The client's authentication information is passed to the server when the RPC call is made.</p>
<p>Only the <code>NULL</code> and the <code>SYS</code> style of authentication is discussed here.</p> <h2>Routines</h2>
<dl> 
<dt><code>auth_destroy</code>()</dt> 
<dd>A function macro that destroys the authentication information associated with <var>auth</var>. Destruction usually involves deallocation of private data structures. The use of <var>auth</var> is undefined after calling <code>auth_destroy</code>().</dd> 
<dt><code>authnone_create</code>()</dt> 
<dd>Create and return an RPC authentication handle that passes nonusable authentication information with each remote procedure call. This is the default authentication used by RPC.</dd> 
<dt><code>authsys_create</code>()</dt> 
<dd>Create and return an RPC authentication handle that contains <code>AUTH_SYS</code> authentication information. The <var>host</var> argument is the name of the machine on which the information was created; <var>uid</var> is the user's user ID; <var>gid</var> is the user's current group ID; <var>len</var> and <var>aup_gids</var> refer to a counted array of groups to which the user belongs.</dd> 
<dt><code>authsys_create_default</code>()</dt> 
<dd>Call <code>authsys_create</code>() with the appropriate arguments.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), rpc_clnt_calls(3), rpc_clnt_create(3)</p>
