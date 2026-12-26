---

title: "cifscreds(1)"
name: "cifscreds"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cifscreds/"
description: "cifscreds – manage NTLM credentials in kernel keyring"
---

<p>cifscreds - manage NTLM credentials in kernel keyring</p> <h2>SYNOPSIS</h2>
<pre><code>cifscreds add|clear|clearall|update [-u username] [-d]
  host|domain [-t timeout]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cifscreds</b> program is a tool for managing credentials (username and password) for the purpose of establishing sessions in multiuser mounts.</p>
<p>When a cifs filesystem is mounted with the &quot;multiuser&quot; option, and does not use krb5 authentication, it needs to be able to get the credentials for each user from somewhere. The <b>cifscreds</b> program is the tool used to provide these credentials to the kernel.</p>
<p>The first non-option argument to cifscreds is a command (see the COMMANDS section below). The second non-option argument is a hostname or address, or an NT domain name.</p> <h2>COMMANDS</h2> <dl> 
<dt><b>add</b></dt> 
<dd>Add credentials to the kernel to be used for connecting to the given server, or servers in the given domain.</dd> 
<dt><b>clear</b></dt> 
<dd>Clear credentials for a particular host or domain from the kernel.</dd> 
<dt><b>clearall</b></dt> 
<dd>Clear all cifs credentials from the kernel.</dd> 
<dt><b>update</b></dt> 
<dd>Update stored credentials in the kernel with a new username and password.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-d<b>,</b><b> --domain</b></b></dt> 
<dd>The provided host/domain argument is a NT domainname. <p>Ordinarily the second argument provided to cifscreds is treated as a hostname or IP address. This option causes the cifscreds program to treat that argument as an NT domainname instead.</p> <p>If there are not host specific credentials for the mounted server, then the kernel will next look for a set of domain credentials equivalent to the domain= option provided at mount time.</p> </dd> 
<dt><b>-u<b>,</b><b> --username</b></b></dt> 
<dd>Ordinarily, the username is derived from the unix username of the user adding the credentials. This option allows the user to substitute a different username.</dd> 
<dt><b>-t<b>,</b><b> --timeout</b></b></dt> 
<dd>Sets the key timeout in seconds. If not set, will use the system default timeout for logon keys.</dd>
</dl><h2>NOTES</h2>
<p>The cifscreds utility requires a kernel built with support for the <b>login</b> key type. That key type was added in v3.3 in mainline Linux kernels.</p>
<p>Since <b>cifscreds</b> adds keys to the session keyring, it is highly recommended that one use <b>pam_keyinit</b> to ensure that a session keyring is established at login time.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a>(8)</p> <h2>AUTHORS</h2>
<p>The cifscreds program was originally developed by Igor Druzhinin &lt;&lt;jaxbrigs@gmail.com&gt;&gt;. This manpage and a redesign of the code was done by Jeff Layton &lt;&lt;jlayton@samba.org&gt;&gt;.</p>
