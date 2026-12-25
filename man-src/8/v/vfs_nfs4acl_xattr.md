---
title: "vfs_nfs4acl_xattr(8)"
name: "vfs_nfs4acl_xattr"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_nfs4acl_xattr/"
description: "vfs_nfs4acl_xattr – Save NTFS-ACLs as NFS4 encoded blobs in extended attributes"
---

<p>vfs_nfs4acl_xattr – Save NTFS-ACLs as NFS4 encoded blobs in extended attributes</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = nfs4acl_xattr</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The vfs_nfs4acl_xattr VFS module provides an interoperability layer between the SMB ACLs that clients expect and an NFSv4 ACL implementation a file system might provide.</p>
<p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>nfs4:mode = [ simple | special ]</p>
<p>Controls substitution of special IDs (OWNER@ and GROUP@) on NFS4 ACLs. The use of mode simple is recommended. In this mode only non inheriting ACL entries for the file owner and group are mapped to special IDs.</p><p>The following MODEs are understood by the module:</p> 
<p>•simple(default) - use OWNER@ and GROUP@ special IDs for non inheriting ACEs only.</p>

<p>•special(deprecated) - use OWNER@ and GROUP@ special IDs in ACEs for all file owner and group ACEs.</p>
 <p>nfs4:acedup = [dontcare|reject|ignore|merge]</p>
<p>This parameter configures how Samba handles duplicate ACEs encountered in NFS4 ACLs. They allow creating duplicate ACEs with different bits for same ID, which may confuse the Windows clients.</p><p>Following is the behaviour of Samba for different values :</p> 
<p>•dontcare - copy the ACEs as they come</p>

<p>•reject (deprecated) - stop operation and exit with error on ACL set op</p>

<p>•ignore (deprecated) - don't include the second matching ACE</p>

<p>•merge (default) - bitwise OR the 2 ace.flag fields and 2 ace.mask fields of the 2 duplicate ACEs into 1 ACE</p>
 <p>nfs4:chown = [yes|no]</p>
<p>This parameter allows enabling or disabling the chown supported by the underlying filesystem. This parameter should be enabled with care as it might leave your system insecure.</p><p>Some filesystems allow chown as a) giving b) stealing. It is the latter that is considered a risk.</p>
<p>Following is the behaviour of Samba for different values :</p> 
<p>•yes - Enable chown if as supported by the under filesystem</p>

<p>•no (default) - Disable chown</p>
 <p>nfs4acl_xattr:encoding = [nfs|ndr|xdr]</p>
<p>This parameter configures the marshaling format used in the ACL blob and the default extended attribute name used to store the blob.</p><p>When set to <i>nfs</i> - fetch and store the NT ACL in NFS 4.0 or 4.1 compatible XDR encoding. By default this uses the extended attribute &quot;system.nfs4_acl&quot;. This setting also disables <i>validate_mode</i>.</p>
<p>When set to <i>ndr (default)</i> - store the NT ACL with POSIX draft NFSv4 compatible NDR encoding. By default this uses the extended attribute &quot;security.nfs4acl_ndr&quot;.</p>
<p>When set to <i>xdr</i> - store the NT ACL in a format similar to NFS 4.1 RFC 5661 in XDR encoding. The main differences to RFC 5661 are the use of ids instead of strings as users and group identifiers and an additional attribute per nfsace4. By default this encoding stores the blob in the extended attribute &quot;security.nfs4acl_xdr&quot;.</p> <p>nfs4acl_xattr:version = [40|41]</p>
<p>This parameter configures the NFS4 ACL level. Only <i>41</i> fully supports mapping NT ACLs and should be used. The default is <i>41</i>.</p>
<p>nfs4acl_xattr:default acl style = [posix|windows|everyone]</p>
<p>This parameter determines the type of ACL that is synthesized in case a file or directory lacks an ACL extended attribute.</p><p>When set to <i>posix</i>, an ACL will be synthesized based on the POSIX mode permissions for user, group and others, with an additional ACE for <i>NT Authority\SYSTEM</i> will full rights.</p>
<p>When set to <i>windows</i>, an ACL is synthesized the same way Windows does it, only including permissions for the owner and <i>NT Authority\SYSTEM</i>.</p>
<p>When set to <i>everyone</i>, an ACL is synthesized giving full permissions to everyone (S-1-1-0).</p>
<p>The default for this option is <i>everyone</i>.</p> <p>nfs4acl_xattr:xattr_name = STRING</p>
<p>This parameter configures the extended attribute name used to store the marshaled ACL.</p><p>The default depends on the setting for <i>nfs4acl_xattr:encoding</i>.</p> <p>nfs4acl_xattr:nfs4_id_numeric = yes|no (default: no)</p>
<p>This parameter tells the module how the NFS4 server encodes user and group identifiers on the network. With the default setting the module expects identifiers encoded as per the NFS4 RFC as user@domain.</p><p>When set to <i>yes</i>, the module expects the identifiers as numeric string.</p>
<p>The default for this options<i>no</i>.</p> <p>nfs4acl_xattr:validate_mode = yes|no</p>
<p>This parameter configures whether the module enforces the POSIX mode is set to 0777 for directories and 0666 for files. If this constrained is not met, the xattr with the ACL blob is discarded.</p><p>The default depends on the setting for <i>nfs4acl_xattr:encoding</i>: when set to <i>nfs</i> this setting is disabled by default, otherwise it is enabled.</p> <h2>EXAMPLES</h2>
<p>A directory can be exported via Samba using this module as follows:</p>
 <pre>      <i>[samba_gpfs_share]</i>
      <b>vfs objects = nfs4acl_xattr</b>
      <b>path = /foo/bar</b></pre> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
