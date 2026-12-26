---

title: "getcifsacl(1)"
name: "getcifsacl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getcifsacl/"
description: "getcifsacl – Userspace helper to display an ACL in a security descriptor for Common Internet File System (CIFS)"
---

<p>getcifsacl - Userspace helper to display an ACL in a security descriptor for Common Internet File System (CIFS)</p> <h2>SYNOPSIS</h2>
<pre><code>getcifsacl [-v|-r] {file system object}</code></pre><h2>DESCRIPTION</h2>
<p>This tool is part of the cifs-utils suite.</p>
<p><b>getcifsacl</b> is a userspace helper program for the Linux CIFS client file system. It is intended to display a security descriptor, including DACL and SACL for a file system object.</p>
<p>This program uses a plugin to handle the mapping of SIDs to user and group names. <i>/etc/cifs-utils/idmap-plugin</i> should be a symlink that points to the correct plugin to use.</p>
<p>Fields of an ACE such as SID, type, flags, and mask are displayed separated by /. Numeric values of type, flags, and mask are displayed in hexadecimal format.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-v</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-r</b></dt> 
<dd>Display a security descriptor in raw mode. Values such as type and flags are displayed in hexadecimal format, a SID is not mapped to a name.</dd> 
<dt><b>-R</b></dt> 
<dd>List the ACLs of all files and directories recursively.</dd>
</dl><h2>NOTES</h2>
<p>Kernel support for getcifsacl/setcifsacl utilities was initially introduced in the 2.6.37 kernel.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mount-cifs/">mount.cifs</a>(8), <a href="/docs/linux/man/1-setcifsacl/">setcifsacl</a>(1)</p> <h2>AUTHOR</h2>
<p>Shirish Pargaonkar wrote the getcifsacl program.</p>
<p>The Linux CIFS Mailing list is the preferred place to ask questions regarding these programs.</p>
