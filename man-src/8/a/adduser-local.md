---
title: "adduser.local(8)"
name: "adduser-local"
section: "8"
letter: "a"
url: "/docs/linux/man/8-adduser-local/"
description: "adduser.local, deluser.local – hook for local actions in adduser and deluser"
---

<p>adduser.local, deluser.local – hook for local actions in adduser and deluser</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>adduser.local</code></td> <td>[<b><i>username</i></b><i>]</i> [<b><i>uid</i></b><i>]</i> [<b><i>gid</i></b><i>]</i> [<b><i>home-directory</i></b><i>]</i></td> </tr>
</table><table> <tr> <td><code>deluser.local</code></td> <td>[<b><i>username</i></b><i>]</i> [<b><i>uid</i></b><i>]</i> [<b><i>gid</i></b><i>]</i> [<b><i>home-directory</i></b><i>]</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>adduser.local</b> and <b>deluser.local</b> can be placed by the local admin into <i>/usr/local/sbin</i> and will be called by <b>adduser</b> and <b>deluser</b> respectively in order to do locally relevant setup and cleanup actions.</p>
<p>The hooks are called while the adduser/deluser lock is active. They must therefore not call back to adduser/deluser themselves.</p> <h2>RETURN VALUE</h2>
<p>Return values from the hooks are ignored.</p>
 <h2>ENVIRONMENT</h2>
<p><b>VERBOSE</b></p>
<dl> 
<dt>0</dt> 
<dd>if --quiet is specified</dd> 
<dt>1</dt> 
<dd>if neither --quiet nor --debug is specified</dd> 
<dt>2</dt> 
<dd>if --debug is specified  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>adduser.conf</b>(5), <b>deluser.conf</b>(5), <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8), <b><a href="/docs/linux/man/8-deluser/">deluser</a></b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8), Debian Policy 9.2.2.</p>
