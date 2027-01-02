---
title: "sbuild-adduser(8)"
name: "sbuild-adduser"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sbuild-adduser/"
description: "sbuild-adduser – add an sbuild user"
---

<p>sbuild-adduser – add an sbuild user</p> <h2>SYNOPSIS</h2>
<pre><code>sbuild-adduser [-h|--help | -V|--version] USER1 [USER2 [USERn...]]</code></pre><h2>DESCRIPTION</h2>
<p>Note that this tool is only useful for the schroot backend. Debian buildds have switched to the unshare backend in 2024.</p>
<p><b>sbuild-adduser</b> adds the specified users to the <i>sbuild</i> group, granting them the privilege to build packages with <b>sbuild</b>(1). The <b>schroot</b>(1) configuration must permit the user to obtain root permissions in the chroot via the <i>root-users</i> and <i>root-groups</i> options in <i>schroot.conf</i>, because this is required to install and remove build-dependencies inside the chroot. This is normally done using the <i>sbuild</i> group, but additional users or groups may be added in order to grant finer-grained permissions, for example to restrict individual users to particular chroots.</p> <h2>OPTIONS</h2> <h3>Actions</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this manual.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.</dd>
</dl> <h3>User selection</h3>
<dl> 
<dt><b>USER</b></dt> 
<dd>The user to be granted sbuild access.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To allow user <i>rleigh</i> sbuild access:</p>
<p>% <b>sudo sbuild-adduser rleigh</b><b></b> <br/>
</p> <h2>AUTHORS</h2>
<pre>Roger Leigh.</pre> <h2>COPYRIGHT</h2>
<pre>Copyright © 2006–2008 Roger Leigh &lt;rleigh@debian.org&gt;.</pre> <h2>SEE ALSO</h2>
<p><b>sbuild</b>(1), <b>sbuild-setup</b>(7), <b>schroot.conf</b>(5).</p>
