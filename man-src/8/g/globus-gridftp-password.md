---
title: "globus-gridftp-password(8)"
name: "globus-gridftp-password"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-gridftp-password/"
description: "globus-gridftp-password – creates an encrypted password to be used for an user of the Globus GridFTP server"
---

<p>globus-gridftp-password – creates an encrypted password to be used for an user of the Globus GridFTP server</p> <h2>SYNOPSYS</h2>
<p>globus-gridftp-password</p> <h2>DESCRIPTION</h2>
<p>Create encrypted user passwords to be used with the GridFTP server in case it is configured to use clear text password. However, this type of functionality is not recommended, unless the network is trusted.</p>
<p>The <b>globus-gridftp-password</b> command asks for a password and generates a line in the same format as the standard password file (see file <b>/etc/passwd</b>). Such a line can be appended to the password file used by the GridFTP server.</p> <h2>EXAMPLE</h2> <pre>% globus-gridftp-password &gt;&gt; pwfile
Password:</pre> <p>Generates a password line for the current user and append it to file &quot;pwfile&quot;.</p> <h2>AUTHOR</h2>
<p>Initiative for Globus in Europe (IGE), http://www.ige-project.eu</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012 Initiative for Globus in Europe (IGE)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-globus-gridftp-server/">globus-gridftp-server</a>(8)</p>
