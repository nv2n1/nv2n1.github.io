---
title: "partimaged-passwd(8)"
name: "partimaged-passwd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-partimaged-passwd/"
description: "partimaged-passwd – Manage partimaged user accounts"
---

<p>partimaged-passwd – Manage partimaged user accounts</p> <h2>SYNTAX</h2>
<p>partimaged-passwd [-Dhl] <i>username</i> <i>password</i> <br/> partimaged-passwd [-Dhl] <i>username</i></p> <h2>DESCRIPTION</h2>
<p>partimaged can either authenticate against local user accounts (This needs access to /etc/shadow. As this is a potential security risk this method is not recommended) or its own password database in <i>/etc/partimaged/passwd.db</i>. To simplify the management of the partimaged user database this tool was written. It allows to easily add and remove users or list the users in the database. All users in this database are allowed to access the partimaged server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b> username</dt> 
<dd>Delete the specified user from the password file.</dd> 
<dt><b>-l</b></dt> 
<dd>List users in password file and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Output help information and exit.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/partimaged/passwd.db</i></p>
 <h2>AUTHORS</h2>
<p>Michael Biebl &lt;biebl@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p>partimaged(8), partimagedusers(5), partimage(1)</p>
