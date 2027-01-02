---
title: "0store-secure-add(1)"
name: "0store-secure-add"
section: "1"
letter: "0"
url: "/docs/linux/man/1-0store-secure-add/"
description: "0store-secure-add – add an implementation to the system cache"
---

<p>0store-secure-add – add an implementation to the system cache</p>
 <h2>SYNOPSIS</h2>
<pre><code>0store-secure-add DIGEST</code></pre><h2>DESCRIPTION</h2>
<p>This command imports the current directory into the system-wide shared Zero Install cache, as /var/cache/0install.net/implementations/DIGEST. This allows a program downloaded by one user to be shared with other users.</p>

<p>The current directory must contain a file called '.manifest' listing all the files to be added (in the format required by DIGEST), and this file must have the given digest. If not, the import is refused. Therefore, it is only possible to add a directory to the cache if its name matches its contents.</p>

<p>It is intended that it be safe to grant untrusted users permission to call this command with elevated privileges. To set this up, see below.</p>
 <h2>SETTING UP SHARING</h2>
<p>To enable sharing, the system administrator should follow these steps:</p>

<p>Create a new system user to own the cache:</p>
<p><b>adduser --system zeroinst</b></p>

<p>Create the shared directory, owned by this new user:</p>
<p><b>mkdir /var/cache/0install.net</b></p>
<p><b>chown zeroinst /var/cache/0install.net</b></p>

<p>Use <a href="/docs/linux/man/8-visudo/">visudo</a>(8) to add these lines to /etc/sudoers:</p>
<p><b>Defaults&gt;zeroinst env_reset,always_set_home</b></p>
<p><b>ALL ALL=(zeroinst) NOPASSWD: /usr/bin/0store-secure-add</b></p>

<p>Create a script called <b>0store-secure-add-helper</b> in PATH to call it. This script must be executable and contain these two lines:</p>
<p><b>#!/bin/sh</b></p>
<p><b>exec sudo -S -u zeroinst /usr/bin/0store-secure-add &quot;$@&quot; &lt; /dev/null</b></p>

<p>The other Zero Install programs will call this helper script automatically.</p>
 <h2>FILES</h2>
<dl> 
<dt>/var/cache/0install.net/implementations</dt> 
<dd>System-wide Zero Install cache.  </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2009 Thomas Leonard.</p>

<p>You may redistribute copies of this program under the terms of the GNU Lesser General Public License.</p>
 <h2>BUGS</h2>
<p>This program is EXPERIMENTAL. It has not been audited. Do not use it yet in security-critial environments.</p>

<p>The env_reset line in sudoers may not be required. <a href="/docs/linux/man/1-sudo/">sudo</a>(1) seems to do it automatically.</p>

<p>If sudo let us check whether we could call a command then we could switch to using it automatically, instead of needing to add the helper script. Currently, sudo delays for one second and writes to auth.log if we try to use this system when it hasn't been set up.</p>

<p>Please report bugs to the developer mailing list:</p>
<p>http://0install.net/support.html</p>
 <h2>AUTHOR</h2>
<p>Zero Install was created by Thomas Leonard.</p>
 <h2>SEE ALSO</h2>
<p>0store(1)</p>

<p>The Zero Install web-site:</p>
<p><b>http://0install.net</b></p>
