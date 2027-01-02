---
title: "ltsp-remoteapps(8)"
name: "ltsp-remoteapps"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ltsp-remoteapps/"
description: "ltsp remoteapps – run applications on the LTSP server via ssh -X"
---

<p><b>ltsp remoteapps</b> - run applications on the LTSP server via ssh -X</p>
 <h2>SYNOPSIS</h2>
<pre><code>ltsp [ltsp-options] remoteapps application [parameters] ...
ltsp [ltsp-options] remoteapps [-r register] application ...</code></pre><h2>DESCRIPTION</h2>
<p>Setup passwordless SSH, by ensuring that ~/.ssh/authorized_keys contains one of the public user's SSH keys. Then execute <b>ssh -X server app params</b>. If the user has no SSH keys, a new one is generated. For <b>ltsp remoteapps app</b> to work, /home/username should already be mounted via NFS (on LTSP client boot) or SSHFS (on LTSP user login).</p>
 <h2>OPTIONS</h2>
<p>See the <b>ltsp(8)</b> man page for <i>ltsp-options</i>.</p>
<dl> 
<dt><b>-r</b>, <b>--register</b></dt> 
<dd>Register the specified applications as remoteapps, by creating symlinks in /usr/local/bin/<i>application</i> for each one of them. Since <b>/usr/local/bin</b> usually comes before <b>/usr/bin</b> in <b>$PATH</b>, the remoteapps should be invoked even if the application is selected from the system menu.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following ltsp.conf parameter can be used to register the MATE applications <b>users-admin</b> (Menu ▸ System ▸ Administration ▸ Users and Groups) and <b>mate-about-me</b> (Menu ▸ System ▸ Preferences ▸ Personal ▸ About Me) as remoteapps:</p>

<pre>[clients]
REMOTEAPPS=&quot;users-admin mate-about-me&quot;
</pre>

<p>That way, LTSP users are able to change their passwords or display names. The password change takes effect immediately, while for the new display name to appear in the LTSP client, the sysadmin must run <b>ltsp initrd</b> and the client needs to be rebooted.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2019-2022 the LTSP team, see AUTHORS.</p>
 <h2>SEE ALSO</h2>
<p><b>ltsp</b>(8), <b>ltsp.conf</b>(5), <b>ltsp-dnsmasq</b>(8), <b>ltsp-image</b>(8), <b>ltsp-info</b>(8), <b>ltsp-initrd</b>(8), <b>ltsp-ipxe</b>(8), <b>ltsp-kernel</b>(8), <b>ltsp-nfs</b>(8)</p>

<p>Online documentation is available on https://ltsp.org</p>
