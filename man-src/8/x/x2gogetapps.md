---
title: "x2gogetapps(8)"
name: "x2gogetapps"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gogetapps/"
description: "x2gogetapps – Generate list of Published Applications"
---

<p>x2gogetapps – Generate list of Published Applications</p> <h2>SYNOPSIS</h2>
<pre><code>x2gogetapps</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gogetapps</b> returns a machine-readable list of X2Go Published Applications. This command is evoked from connected X2Go client applications.</p>
<p><b>x2gogetapps</b> is run with normal user privileges.</p>
 <h2>RETURN VALUES</h2>
<p><b>x2gogetapps</b> returns one or multiple items in the below format:</p>
<p> <br/> &lt;icon&gt; <br/> [ ... base64 encoded image information ...] <br/> &lt;/icon&gt; <br/> &lt;desktop&gt; <br/> [ ... selected fields form .desktop file ... ] <br/> &lt;/desktop&gt; <br/> ...</p>
<p>As exitcode <b>x2gogetapps</b> always returns 0.</p>
 <h2>SECURITY INFORMATION / DISCLAIMER</h2>
<p>Users are advised to not misinterpret X2GoServer's Published Application Mode as a security feature.</p>
<p>Even when using Published Application Mode, it is still possible for users to locally configure an X2Go Client with any setting they want, and use that to connect.</p>
<p>So if you're trying to keep users from running a certain application on the host, using Published Application Mode to &quot;lock&quot; the configuration is the *wrong* way. The users will still be able to run that application by creating their own, local configuration file and using that.</p>
<p>To keep users from running an application on the server, you have to use *filesystem permissions*. In the simplest case, this means setting chmod 750 or 550 on the particular application on the host, and making sure the users in question are not the owner and also not a member of the group specified for the application.</p>
 <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
