---

title: "nfsservctl(2)"
name: "nfsservctl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nfsservctl/"
description: "nfsservctl – syscall interface to kernel nfs daemon"
---

<p>nfsservctl – syscall interface to kernel nfs daemon</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/nfsd/syscall.h&gt;
long nfsservctl(int cmd, struct nfsctl_arg *argp,
                union nfsctl_res *resp);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: Since Linux 3.1, this system call no longer exists. It has been replaced by a set of files in the <i>nfsd</i> filesystem; see <b><a href="/docs/linux/man/7-nfsd/">nfsd</a></b>(7).</p>

<pre>/*
 * These are the commands understood by nfsctl().
 */
#define NFSCTL_SVC        0  /* This is a server process.  */
#define NFSCTL_ADDCLIENT  1  /* Add an NFS client.  */
#define NFSCTL_DELCLIENT  2  /* Remove an NFS client.  */
#define NFSCTL_EXPORT     3  /* Export a filesystem.  */
#define NFSCTL_UNEXPORT   4  /* Unexport a filesystem.  */
#define NFSCTL_UGIDUPDATE 5  /* Update a client's UID/GID map
                                (only in Linux 2.4.x and earlier).  */
#define NFSCTL_GETFH      6  /* Get a file handle (used by mountd(8))
                                (only in Linux 2.4.x and earlier).  */
struct nfsctl_arg {
    int                       ca_version;     /* safeguard */
    union {
        struct nfsctl_svc     u_svc;
        struct nfsctl_client  u_client;
        struct nfsctl_export  u_export;
        struct nfsctl_uidmap  u_umap;
        struct nfsctl_fhparm  u_getfh;
        unsigned int          u_debug;
    } u;
}
union nfsctl_res {
        struct knfs_fh          cr_getfh;
        unsigned int            cr_debug;
};
</pre><h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Removed in Linux 3.1. Removed in glibc 2.28.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-nfsd/">nfsd</a></b>(7)</p>
