---
title: "vfs_acl_xattr(8)"
name: "vfs_acl_xattr"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_acl_xattr/"
description: "vfs_acl_xattr – Save NTFS-ACLs in Extended Attributes (EAs)"
---

<p>vfs_acl_xattr – Save NTFS-ACLs in Extended Attributes (EAs)</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = acl_xattr</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>This module is made for systems which do not support standardized NFS4 ACLs but only a deprecated POSIX ACL draft implementation. This is usually the case on Linux systems. Systems that do support just use NFSv4 ACLs directly instead of this module. Such support is usually provided by the filesystem VFS module specific to the underlying filesystem that supports NFS4 ACLs</p>
<p>The vfs_acl_xattr VFS module stores NTFS Access Control Lists (ACLs) in Extended Attributes (EAs). This enables the full mapping of Windows ACLs on Samba servers even if the ACL implementation is not capable of doing so.</p>
<p>The NT ACLs are stored in the <i>security.NTACL</i> extended attribute of files and directories in a form containing the Windows SID representing the users and groups in the ACL. This is different from the uid and gids stored in local filesystem ACLs and the mapping from users and groups to Windows SIDs must be consistent in order to maintain the meaning of the stored NT ACL That extended attribute is <i>not</i> listed by the Linux command getfattr -d filename. To show the current value, the name of the EA must be specified (e.g. getfattr -n security.NTACL filename).</p>
<p>This module forces the following parameters:</p> 
<p>•inherit acls = true</p>

<p>•dos filemode = true</p>

<p>•force unknown acl user = true</p>
 <p>This module is stackable.</p> <h2>OPTIONS</h2>
<p>acl_xattr:security_acl_name = NAME</p>
<p>This option allows to redefine the default location for the NTACL extended attribute (xattr). If not set, NTACL xattrs are written to security.NTACL which is a protected location, which means the content of the security.NTACL attribute is not accessible from normal users outside of Samba. When this option is set to use a user-defined value, e.g. user.NTACL then any user can potentially access and overwrite this information. The module prevents access to this xattr over SMB, but the xattr may still be accessed by other means (eg local access, SSH, NFS). This option must only be used when this consequence is clearly understood and when specific precautions are taken to avoid compromising the ACL content.</p>
<p>acl_xattr:ignore system acls = [yes|no]</p>
<p>When set to <i>yes</i>, a best effort mapping from/to the POSIX draft ACL layer will <i>not</i> be done by this module. The default is <i>no</i>, which means that Samba keeps setting and evaluating both the system ACLs and the NT ACLs. This is better if you need your system ACLs be set for local or NFS file access, too. If you only access the data via Samba you might set this to yes to achieve better NT ACL compatibility.</p><p>If <i>acl_xattr:ignore system acls</i> is set to <i>yes</i>, the following additional settings will be enforced:</p> 
<p>•create mask = 0666</p>

<p>•directory mask = 0777</p>

<p>•map archive = no</p>

<p>•map hidden = no</p>

<p>•map readonly = no</p>

<p>•map system = no</p>

<p>•store dos attributes = yes</p>
 <p>acl_xattr:default acl style = [posix|windows|everyone]</p>
<p>This parameter determines the type of ACL that is synthesized in case a file or directory lacks an <i>security.NTACL</i> xattr.</p><p>When set to <i>posix</i>, an ACL will be synthesized based on the POSIX mode permissions for user, group and others, with an additional ACE for <i>NT Authority\SYSTEM</i> will full rights.</p>
<p>When set to <i>windows</i>, an ACL is synthesized the same way Windows does it, only including permissions for the owner and <i>NT Authority\SYSTEM</i>.</p>
<p>When set to <i>everyone</i>, an ACL is synthesized giving full permissions to everyone (S-1-1-0).</p>
<p>The default for this option is <i>posix</i>.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
