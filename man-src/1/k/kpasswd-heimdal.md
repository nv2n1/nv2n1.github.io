---
title: "kpasswd.heimdal(1)"
name: "kpasswd-heimdal"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kpasswd-heimdal/"
description: "kpasswd – Kerberos 5 password changing program"
---

<p><code>kpasswd</code> – Kerberos 5 password changing program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kpasswd</code></td> <td>[<code>--admin-principal=</code><var>principal</var>] [<code>-c</code> <var>cache</var> | <code>--cache=</code><var>cache</var>] [<var>principal ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>kpasswd</code> is the client for changing passwords.</p>
<p>If administrator principal is given that principal is used to change the password.</p>
<p>Multiple passwords for different users can be changed at the same time, then the administrator principal will be used. If the administrator isn't specified on the command prompt, the principal of the default credential cache will be used.</p>
<p>If a credential cache is given, the <code>--admin-principal</code> flag is ignored and use the default name of the credential cache is used instead.</p> <h2>DIAGNOSTICS</h2>
<p>If the password quality check fails or some other error occurs, an explanation is printed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-kpasswdd/">kpasswdd</a>(8)</p>
