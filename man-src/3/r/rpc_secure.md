---
title: "rpc_secure(3)"
name: "rpc_secure"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpc_secure/"
description: "rpc_secure – library routines for secure remote procedure calls"
---

<p><code>rpc_secure</code> – library routines for secure remote procedure calls</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rpc/rpc.h&gt;
AUTH *
authdes_create(char *name, unsigned window, struct sockaddr *addr, des_block *ckey);
AUTH *
authdes_pk_create(char *name, netobj *publickey, unsigned window, struct sockaddr *addr, des_block *ckey);
int
authdes_getucred(struct authdes_cred *adc, uid_t *uid, gid_t *gid, int *grouplen, gid_t *groups);
int
getnetname(char *name);
int
host2netname(char *name, const char *host, const char *domain);
int
key_decryptsession(const char *remotename, des_block *deskey);
int
key_encryptsession(const char *remotename, des_block *deskey);
int
key_gendes(des_block *deskey);
int
key_setsecret(const char *key);
int
netname2host(char *name, char *host, int hostlen);
int
netname2user(char *name, uid_t *uidp, gid_t *gidp, int *gidlenp, gid_t *gidlist);
int
user2netname(char *name, const uid_t uid, const char *domain);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are part of the RPC library. They implement DES Authentication. See <a href="/docs/linux/man/3-rpc/">rpc</a>(3) for further details about RPC.</p>
<p>The <code>authdes_create</code>() is the first of two routines which interface to the RPC secure authentication system, known as DES authentication. The second is <code>authdes_getucred</code>(), below.</p>
<p>Note: the keyserver daemon keyserv(8) must be running for the DES authentication system to work.</p>
<p>The <code>authdes_create</code>() function, used on the client side, returns an authentication handle that will enable the use of the secure authentication system. The first argument <var>name</var> is the network name, or <var>netname</var>, of the owner of the server process. This field usually represents a <var>hostname</var> derived from the utility routine <code>host2netname</code>(), but could also represent a user name using <code>user2netname</code>(). The second field is window on the validity of the client credential, given in seconds. A small window is more secure than a large one, but choosing too small of a window will increase the frequency of resynchronizations because of clock drift. The third argument <var>addr</var> is optional. If it is <code>NULL</code>, then the authentication system will assume that the local clock is always in sync with the server's clock, and will not attempt resynchronizations. If an address is supplied, however, then the system will use the address for consulting the remote time service whenever resynchronization is required. This argument is usually the address of the RPC server itself. The final argument <var>ckey</var> is also optional. If it is <code>NULL</code>, then the authentication system will generate a random DES key to be used for the encryption of credentials. If it is supplied, however, then it will be used instead.</p>
<p>The <code>authdes_pk_create</code>() function is identical to <code>authdes_create</code>(), except that the public key needs to be provided at calling time and will not looked up by this function itself.</p>
<p>The <code>authdes_getucred</code>() function, the second of the two DES authentication routines, is used on the server side for converting a DES credential, which is operating system independent, into a UNIX credential. This routine differs from utility routine <code>netname2user</code>() in that <code>authdes_getucred</code>() pulls its information from a cache, and does not have to do a Yellow Pages lookup every time it is called to get its information.</p>
<p>The <code>getnetname</code>() function installs the unique, operating-system independent netname of the caller in the fixed-length array <var>name</var>. Returns <code>TRUE</code> if it succeeds and <code>FALSE</code> if it fails.</p>
<p>The <code>host2netname</code>() function converts from a domain-specific hostname to an operating-system independent netname. Returns <code>TRUE</code> if it succeeds and <code>FALSE</code> if it fails. Inverse of <code>netname2host</code>().</p>
<p>The <code>key_decryptsession</code>() function is an interface to the keyserver daemon, which is associated with RPC's secure authentication system (DES authentication). User programs rarely need to call it, or its associated routines <code>key_encryptsession</code>(), <code>key_gendes</code>() and <code>key_setsecret</code>(). System commands such as <a href="/docs/linux/man/1-login/">login</a>(1) and the RPC library are the main clients of these four routines.</p>
<p>The <code>key_decryptsession</code>() function takes a server netname and a DES key, and decrypts the key by using the public key of the server and the secret key associated with the effective uid of the calling process. It is the inverse of <code>key_encryptsession</code>().</p>
<p>The <code>key_encryptsession</code>() function is a keyserver interface routine. It takes a server netname and a des key, and encrypts it using the public key of the server and the secret key associated with the effective uid of the calling process. It is the inverse of <code>key_decryptsession</code>().</p>
<p>The <code>key_gendes</code>() function is a keyserver interface routine. It is used to ask the keyserver for a secure conversation key. Choosing one &quot;random&quot; is usually not good enough, because the common ways of choosing random numbers, such as using the current time, are very easy to guess.</p>
<p>The <code>key_setsecret</code>() function is a keyserver interface routine. It is used to set the key for the effective <var>uid</var> of the calling process.</p>
<p>The <code>netname2host</code>() function converts from an operating-system independent netname to a domain-specific hostname. Returns <code>TRUE</code> if it succeeds and <code>FALSE</code> if it fails. Inverse of <code>host2netname</code>().</p>
<p>The <code>netname2user</code>() function converts from an operating-system independent netname to a domain-specific user ID. Returns <code>TRUE</code> if it succeeds and <code>FALSE</code> if it fails. Inverse of <code>user2netname</code>().</p>
<p>The <code>user2netname</code>() function converts from a domain-specific username to an operating-system independent netname. Returns <code>TRUE</code> if it succeeds and <code>FALSE</code> if it fails. Inverse of <code>netname2user</code>().</p> <h2>AVAILABILITY</h2>
<p>These functions are part of libtirpc.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-rpc/">rpc</a>(3), <a href="/docs/linux/man/3-xdr/">xdr</a>(3)</p>
<p>The following manuals:</p>
<p><cite><i>Remote Procedure Calls: Protocol Specification</i>.</cite></p>
<p><cite><i>Remote Procedure Call Programming Guide</i>.</cite></p>
<p><cite><i>Rpcgen Programming Guide</i>.</cite></p>
<p><cite><i>RPC: Remote Procedure Call Protocol Specification</i>, RFC1050, Sun Microsystems Inc., USC-ISI.</cite></p>
