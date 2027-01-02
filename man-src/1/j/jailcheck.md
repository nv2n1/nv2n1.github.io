---
title: "jailcheck(1)"
name: "jailcheck"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jailcheck/"
description: "jailcheck – Simple utility program to test running sandboxes"
---

<p>jailcheck – Simple utility program to test running sandboxes</p> <h2>SYNOPSIS</h2>
<pre><code>sudo jailcheck [OPTIONS] [directory]</code></pre><h2>DESCRIPTION</h2>
<p>jailcheck attaches itself to all sandboxes started by the user and performs some basic tests on the sandbox filesystem:</p>
<dl> 
<dt><b>1. Virtual directories</b></dt> 
<dd>jailcheck extracts a list with the main virtual directories installed by the sandbox. These directories are build by firejail at startup using --private* and --whitelist commands.</dd> 
<dt><b>2. Noexec test</b></dt> 
<dd>jailcheck inserts executable programs in /home/username, /tmp, and /var/tmp directories and tries to run them from inside the sandbox, thus testing if the directory is executable or not.</dd> 
<dt><b>3. Read access test</b></dt> 
<dd>jailcheck creates test files in the directories specified by the user and tries to read them from inside the sandbox.</dd> 
<dt><b>4. AppArmor test</b></dt> 
 
<dt><b>5. Seccomp test</b></dt> 
 
<dt><b>6. Networking test</b></dt> 

</dl>
<p>The program should be started using <b>sudo</b> or <b>doas</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Print debug messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Print options and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and exit.</dd> 
<dt><b>[directory]</b></dt> 
<dd>One or more directories in user home to test for read access. ~/.ssh and ~/.gnupg are tested by default.  </dd>
</dl> <h2>OUTPUT</h2>
<p>For each sandbox detected we print the following line:</p>
<p>	PID:USER:Sandbox Name:Command</p>
<p>It is followed by relevant sandbox information, such as the virtual directories and various warnings.</p>
 <h2>EXAMPLE</h2>
<p>$ sudo jailcheck <br/> 2014:netblue::firejail /usr/bin/gimp <br/> Virtual dirs: /tmp, /var/tmp, /dev, /usr/share, <br/> Warning: I can run programs in /home/netblue <br/> Networking: disabled</p>
<p>2055:netblue::firejail /usr/bin/ssh -X netblue@x.y.z.net <br/> Virtual dirs: /var/tmp, /dev, /usr/share, /run/user/1000, <br/> Warning: I can read ~/.ssh <br/> Networking: enabled</p>
<p>2186:netblue:libreoffice:firejail --appimage /opt/LibreOffice-fresh.appimage <br/> Virtual dirs: /tmp, /var/tmp, /dev, <br/> Networking: enabled</p>
<p>26090:netblue::/usr/bin/firejail /opt/firefox/firefox <br/> Virtual dirs: /home/netblue, /tmp, /var/tmp, /dev, /etc, /usr/share, <br/> /run/user/1000, <br/> Networking: enabled</p>
<p>26160:netblue:tor:firejail --private=~/tor-browser_en-US ./start-tor <br/> Warning: AppArmor not enabled <br/> Virtual dirs: /home/netblue, /tmp, /var/tmp, /dev, /etc, /bin, <br/> /usr/share, /run/user/1000, <br/> Warning: I can run programs in /home/netblue <br/> Networking: enabled</p>

 <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Homepage: <a href="https://firejail.wordpress.com">https://firejail.wordpress.com</a></p> <h2>SEE ALSO</h2>
<p><b>firejail</b>(1), <b>firemon</b>(1), <b>firecfg</b>(1), <b>firejail-profile</b>(5), <b>firejail-login</b>(5), <b>firejail-users</b>(5),</p>
