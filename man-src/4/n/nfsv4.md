---
title: "nfsv4(4)"
name: "nfsv4"
section: "4"
letter: "n"
url: "/docs/linux/man/4-nfsv4/"
description: "NFSv4 – NFS Version 4 Protocol"
---

<p><code>NFSv4</code> – NFS Version 4 Protocol</p> <h2>DESCRIPTION</h2>
<p>The NFS client and server provides support for the NFSv4 specification; see Network File System (NFS) Version 4 Protocol RFC 7530 and Network File System (NFS) Version 4 Minor Version 1 Protocol RFC 5661. The protocol is somewhat similar to NFS Version 3, but differs in significant ways. It uses a single compound RPC that concatenates operations to-gether. Each of these operations are similar to the RPCs of NFS Version 3. The operations in the compound are performed in order, until one of them fails (returns an error) and then the RPC terminates at that point.</p>
<p>It has integrated locking support, which implies that the server is no longer stateless. As such, the <code>NFSv4</code> server remains in recovery mode for a grace period (always greater than the lease duration the server uses) after a reboot. During this grace period, clients may recover state but not perform other open/lock state changing operations. To provide for correct recovery semantics, a small file described by stablerestart(5) is used by the server during the recovery phase. If this file is missing or empty, there is a backup copy maintained by <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) that will be used. If either file is missing, they will be created by the <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8). If both the file and the backup copy are empty, it will result in the server starting without providing a grace period for recovery. Note that recovery only occurs when the server machine is rebooted, not when the <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) are just restarted.</p>
<p>It provides several optional features not present in NFS Version 3:</p>
 <pre>- NFS Version 4 ACLs
- Referrals, which redirect subtrees to other servers
  (not yet implemented)
- Delegations, which allow a client to operate on a file locally
- pNFS, where I/O operations are separated from Metadata operations</pre> <p>The <code>NFSv4</code> protocol does not use a separate mount protocol and assumes that the server provides a single file system tree structure, rooted at the point in the local file system tree specified by one or more</p>
 <pre>V4: &lt;rootdir&gt; [-sec=secflavors] [host(s) or net]</pre> <p>line(s) in the <a href="/docs/linux/man/5-exports/">exports</a>(5) file. (See <a href="/docs/linux/man/5-exports/">exports</a>(5) for details.) The <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8) allows a limited subset of operations to be performed on non-exported subtrees of the local file system, so that traversal of the tree to the exported subtrees is possible. As such, the ``&lt;rootdir&gt;'' can be in a non-exported file system. The exception is ZFS, which checks exports and, as such, all ZFS file systems below the ``&lt;rootdir&gt;'' must be exported. However, the entire tree that is rooted at that point must be in local file systems that are of types that can be NFS exported. Since the <code>NFSv4</code> file system is rooted at ``&lt;rootdir&gt;'', setting this to anything other than ``/'' will result in clients being required to use different mount paths for <code>NFSv4</code> than for NFS Version 2 or 3. Unlike NFS Version 2 and 3, Version 4 allows a client mount to span across multiple server file systems, although not all clients are capable of doing this.</p>
<p><code>NFSv4</code> uses strings for users and groups instead of numbers. On the wire, these strings can either have the numbers in the string or take the form:</p>
 <pre>&lt;user&gt;@&lt;dns.domain&gt;</pre> <p>where ``&lt;dns.domain&gt;'' is not the same as the DNS domain used for host name lookups, but is usually set to the same string. Most systems set this ``&lt;dns.domain&gt;'' to the domain name part of the machine's <a href="/docs/linux/man/1-hostname/">hostname</a>(1) by default. However, this can normally be overridden by a command line option or configuration file for the daemon used to do the name&lt;-&gt;number mapping. Under FreeBSD, the mapping daemon is called nfsuserd(8) and has a command line option that overrides the domain component of the machine's hostname. For use of this form of string on <code>NFSv4</code>, either client or server, this daemon must be running.</p>
<p>The form where the numbers are in the strings can only be used for AUTH_SYS. To configure your systems this way, the nfsuserd(8) daemon does not need to be running on the server, but the following sysctls need to be set to 1 on the server.</p>
 <pre>vfs.nfs.enable_uidtostring
vfs.nfsd.enable_stringtouid</pre> <p>On the client, the sysctl</p>
 <pre>vfs.nfs.enable_uidtostring</pre> <p>must be set to 1 and the nfsuserd(8) daemon does not need to be running.</p>
<p>If these strings are not configured correctly, ``ls -l'' will typically report a lot of ``nobody'' and ``nogroup'' ownerships.</p>
<p>Although uid/gid numbers are no longer used in the <code>NFSv4</code> protocol except optionally in the above strings, they will still be in the RPC authentication fields when using AUTH_SYS (sec=sys), which is the default. As such, in this case both the user/group name and number spaces must be consistent between the client and server.</p>
<p>However, if you run <code>NFSv4</code> with RPCSEC_GSS (sec=krb5, krb5i, krb5p), only names and KerberosV tickets will go on the wire.</p> <h2>SERVER SETUP</h2>
<p>To set up the NFS server that supports <code>NFSv4</code>, you will need to set the variables in rc.conf(5) as follows:</p>
 <pre>nfs_server_enable=&quot;YES&quot;
nfsv4_server_enable=&quot;YES&quot;</pre> <p>plus</p>
 <pre>nfsuserd_enable=&quot;YES&quot;</pre> <p>if the server is using the ``&lt;user&gt;@&lt;domain&gt;'' form of user/group strings or is using the ``-manage-gids'' option for nfsuserd(8).</p>
<p>You will also need to add at least one ``V4:'' line to the <a href="/docs/linux/man/5-exports/">exports</a>(5) file for <code>NFSv4</code> to work.</p>
<p>If the file systems you are exporting are only being accessed via <code>NFSv4</code> there are a couple of <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables that you can change, which might improve performance.</p>
<dl> 
<dt><code>vfs.nfsd.issue_delegations</code></dt> 
<dd>when set non-zero, allows the server to issue Open Delegations to clients. These delegations permit the client to manipulate the file locally on the client. Unfortunately, at this time, client use of delegations is limited, so performance gains may not be observed. This can only be enabled when the file systems being exported to <code>NFSv4</code> clients are not being accessed locally on the server and, if being accessed via NFS Version 2 or 3 clients, these clients cannot be using the NLM.</dd> 
<dt><code>vfs.nfsd.enable_locallocks</code></dt> 
<dd>can be set to 0 to disable acquisition of local byte range locks. Disabling local locking can only be done if neither local accesses to the exported file systems nor the NLM is operating on them.</dd>
</dl>
<p>Note that Samba server access would be considered ``local access'' for the above discussion.</p>
<p>To build a kernel with the NFS server that supports <code>NFSv4</code> linked into it, the</p>
 <pre>options	NFSD</pre> <p>must be specified in the kernel's config(5) file.</p> <h2>CLIENT MOUNTS</h2>
<p>To do an <code>NFSv4</code> mount, specify the ``nfsv4'' option on the mount_nfs(8) command line. This will force use of the client that supports <code>NFSv4</code> plus set ``tcp'' and <code>NFSv4</code>.</p>
<p>The nfsuserd(8) must be running if name&lt;-&gt;uid/gid mapping is being used, as above. Also, since an <code>NFSv4</code> mount uses the host uuid to identify the client uniquely to the server, you cannot safely do an <code>NFSv4</code> mount when</p>
 <pre>hostid_enable=&quot;NO&quot;</pre> <p>is set in rc.conf(5).</p>
<p>If the <code>NFSv4</code> server that is being mounted on supports delegations, you can start the nfscbd(8) daemon to handle client side callbacks. This will occur if</p>
 <pre>nfsuserd_enable=&quot;YES&quot;	&lt;-- If name&lt;-&gt;uid/gid mapping is being used.
nfscbd_enable=&quot;YES&quot;</pre> <p>are set in rc.conf(5).</p>
<p>Without a functioning callback path, a server will never issue Delegations to a client.</p>
<p>For NFSv4.0, by default, the callback address will be set to the IP address acquired via rtalloc() in the kernel and port# 7745. To override the default port#, a command line option for nfscbd(8) can be used.</p>
<p>To get callbacks to work when behind a NAT gateway, a port for the callback service will need to be set up on the NAT gateway and then the address of the NAT gateway (host IP plus port#) will need to be set by assigning the <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variable vfs.nfs.callback_addr to a string of the form:</p>
<p>N.N.N.N.N.N</p>
<p>where the first 4 Ns are the host IP address and the last two are the port# in network byte order (all decimal #s in the range 0-255).</p>
<p>For NFSv4.1, the callback path (called a backchannel) uses the same TCP connection as the mount, so none of the above applies and should work through gateways without any issues.</p>
<p>To build a kernel with the client that supports <code>NFSv4</code> linked into it, the option</p>
 <pre>options	NFSCL</pre> <p>must be specified in the kernel's config(5) file.</p>
<p>Options can be specified for the nfsuserd(8) and nfscbd(8) daemons at boot time via the ``nfsuserd_flags'' and ``nfscbd_flags'' rc.conf(5) variables.</p>
<p>NFSv4 mount(s) against exported volume(s) on the same host are not recommended, since this can result in a hung NFS server. It occurs when an nfsd thread tries to do an NFSv4 VOP_RECLAIM()/Close RPC as part of acquiring a new vnode. If all other nfsd threads are blocked waiting for lock(s) held by this nfsd thread, then there isn't an nfsd thread to service the Close RPC.</p> <h2>FILES</h2>
<dl> 
<dt>/var/db/nfs-stablerestart</dt> 
<dd>NFS V4 stable restart file</dd> 
<dt>/var/db/nfs-stablerestart.bak</dt> 
<dd>backup copy of the file</dd>
</dl> <h2>SEE ALSO</h2>
<p>stablerestart(5), <a href="/docs/linux/man/8-mountd/">mountd</a>(8), nfscbd(8), <a href="/docs/linux/man/8-nfsd/">nfsd</a>(8), nfsdumpstate(8), nfsrevoke(8), nfsuserd(8)</p> <h2>BUGS</h2>
<p>At this time, there is no recall of delegations for local file system operations. As such, delegations should only be enabled for file systems that are being used solely as NFS export volumes and are not being accessed via local system calls nor services such as Samba.</p>
