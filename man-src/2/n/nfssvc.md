---
title: "nfssvc(2)"
name: "nfssvc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nfssvc/"
description: "nfssvc – NFS services"
---

<p><code>nfssvc</code> – NFS services</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/param.h&gt;
#include &lt;sys/mount.h&gt;
#include &lt;sys/time.h&gt;
#include &lt;nfs/rpcv2.h&gt;
#include &lt;nfsserver/nfs.h&gt;
#include &lt;unistd.h&gt;
int
nfssvc(int flags, void *argstructp);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nfssvc</code>() system call is used by the NFS daemons to pass information into and out of the kernel and also to enter the kernel as a server daemon. The <var>flags</var> argument consists of several bits that show what action is to be taken once in the kernel and the <var>argstructp</var> points to one of three structures depending on which bits are set in flags.</p>
<p>On the client side, nfsiod(8) calls <code>nfssvc</code>() with the <var>flags</var> argument set to <code>NFSSVC_BIOD</code> and <var>argstructp</var> set to <code>NULL</code> to enter the kernel as a block I/O server daemon. For NQNFS, mount_nfs(8) calls <code>nfssvc</code>() with the <code>NFSSVC_MNTD</code> flag, optionally or'd with the flags <code>NFSSVC_GOTAUTH</code> and <code>NFSSVC_AUTHINFAIL</code> along with a pointer to a</p> <pre>struct nfsd_cargs {
	char		*ncd_dirp;	/* Mount dir path */
	uid_t		ncd_authuid;	/* Effective uid */
	int		ncd_authtype;	/* Type of authenticator */
	int		ncd_authlen;	/* Length of authenticator string */
	u_char		*ncd_authstr;	/* Authenticator string */
	int		ncd_verflen;	/* and the verifier */
	u_char		*ncd_verfstr;
	NFSKERBKEY_T	ncd_key;	/* Session key */
};</pre> <p>structure. The initial call has only the <code>NFSSVC_MNTD</code> flag set to specify service for the mount point. If the mount point is using Kerberos, then the mount_nfs(8) utility will return from <code>nfssvc</code>() with <var>errno</var> == <code>ENEEDAUTH</code> whenever the client side requires an ``rcmd'' authentication ticket for the user. The mount_nfs(8) utility will attempt to get the Kerberos ticket, and if successful will call <code>nfssvc</code>() with the flags <code>NFSSVC_MNTD</code> and <code>NFSSVC_GOTAUTH</code> after filling the ticket into the ncd_authstr field and setting the ncd_authlen and ncd_authtype fields of the nfsd_cargs structure. If mount_nfs(8) failed to get the ticket, <code>nfssvc</code>() will be called with the flags <code>NFSSVC_MNTD</code>, <code>NFSSVC_GOTAUTH</code> and <code>NFSSVC_AUTHINFAIL</code> to denote a failed authentication attempt.</p>
<p>On the server side, <code>nfssvc</code>() is called with the flag <code>NFSSVC_NFSD</code> and a pointer to a</p> <pre>struct nfsd_srvargs {
	struct nfsd	*nsd_nfsd;	/* Pointer to in kernel nfsd struct */
	uid_t		nsd_uid;	/* Effective uid mapped to cred */
	uint32_t	nsd_haddr;	/* Ip address of client */
	struct ucred	nsd_cr;		/* Cred. uid maps to */
	int		nsd_authlen;	/* Length of auth string (ret) */
	u_char		*nsd_authstr;	/* Auth string (ret) */
	int		nsd_verflen;	/* and the verifier */
	u_char		*nsd_verfstr;
	struct timeval	nsd_timestamp;	/* timestamp from verifier */
	uint32_t	nsd_ttl;	/* credential ttl (sec) */
	NFSKERBKEY_T	nsd_key;	/* Session key */
};</pre> <p>to enter the kernel as an <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) daemon. Whenever an <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) daemon receives a Kerberos authentication ticket, it will return from <code>nfssvc</code>() with <var>errno</var> == <code>ENEEDAUTH</code>. The <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) utility will attempt to authenticate the ticket and generate a set of credentials on the server for the ``user id'' specified in the field nsd_uid. This is done by first authenticating the Kerberos ticket and then mapping the Kerberos principal to a local name and getting a set of credentials for that user via <a href="/docs/linux/man/3-getpwnam/">getpwnam</a>(3) and <a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a>(3). If successful, the <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) utility will call <code>nfssvc</code>() with the <code>NFSSVC_NFSD</code> and <code>NFSSVC_AUTHIN</code> flags set to pass the credential mapping in nsd_cr into the kernel to be cached on the server socket for that client. If the authentication failed, <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) calls <code>nfssvc</code>() with the flags <code>NFSSVC_NFSD</code> and <code>NFSSVC_AUTHINFAIL</code> to denote an authentication failure.</p>
<p>The master <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) server daemon calls <code>nfssvc</code>() with the flag <code>NFSSVC_ADDSOCK</code> and a pointer to a</p> <pre>struct nfsd_args {
	int	sock;	/* Socket to serve */
	caddr_t	name;	/* Client address for connection based sockets */
	int	namelen;/* Length of name */
};</pre> <p>to pass a server side NFS socket into the kernel for servicing by the <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) daemons.</p> <h2>RETURN VALUES</h2>
<p>Normally <code>nfssvc</code>() does not return unless the server is terminated by a signal when a value of 0 is returned. Otherwise, -1 is returned and the global variable <var>errno</var> is set to specify the error.</p> <h2>ERRORS</h2>
<dl> 
<dt>[<code>ENEEDAUTH</code>]</dt> 
<dd>This special error value is really used for authentication support, particularly Kerberos, as explained above.</dd> 
<dt>[<code>EPERM</code>]</dt> 
<dd>The caller is not the super-user.</dd>
</dl> <h2>SEE ALSO</h2>
<p>mount_nfs(8), <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8), nfsiod(8)</p> <h2>HISTORY</h2>
<p>The <code>nfssvc</code>() system call first appeared in 4.4BSD.</p> <h2>BUGS</h2>
<p>The <code>nfssvc</code>() system call is designed specifically for the NFS support daemons and as such is specific to their requirements. It should really return values to indicate the need for authentication support, since <code>ENEEDAUTH</code> is not really an error. Several fields of the argument structures are assumed to be valid and sometimes to be unchanged from a previous call, such that <code>nfssvc</code>() must be used with extreme care.</p>
