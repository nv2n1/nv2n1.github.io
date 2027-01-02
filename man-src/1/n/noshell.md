---
title: "noshell(1)"
name: "noshell"
section: "1"
letter: "n"
url: "/docs/linux/man/1-noshell/"
description: "noshell – shell for administrative users that should never log in"
---

<p>noshell – shell for administrative users that should never log in</p> <h2>DESCRIPTION</h2>
<p><b>noshell</b> is a shell that can be assigned to system users which need to be active but should never log in to the system. <b>noshell</b> helps monitor attempts to access disabled accounts and logs this into syslog.</p>

<p>If a user attempts to connect to the system through an administrative user that has a valid password and uses <b>noshell</b> as his shell, then the use of <b>noshell</b> will be logged, the connection will be terminated and the user will be unable to gain access to the host.</p>
<p>After connecting the login program might display the timestamp of the last loging. For example, in a remote connection:</p>
 <p>hostileuser@hostile_host% ssh -l adminuser remote_host</p>
<p>adminuser@remote_host's password: *******</p>
<p>(System's /etc/motd)</p>
<p>Last login: Sat Nov 22 23:30:41 2003 from localhost</p>
<p>Connection to remote_host closed.</p>
 <p>If the user is denied access, <b>noshell</b> will send a message to <b>syslog</b> using the LOG_AUTH facility. It does not provide any indication of wether this connection attempt was local or remote, this information must be retrieved from other logs. In the above example the following would get recorded in <b>/var/log/authlog</b>:</p>

 <p>Nov 22 23:30:41 remote_host sshd[9950]: Accepted password for adminuser from hostile_host port 44422 ssh2</p>
<p>Nov 22 23:30:41 remote_host ssh(pam_unix)[9952]: session opened for user adminuser by (uid=1)</p>
<p>Nov 22 23:30:41 remote_host noshell[9953]: Noshell warning: user adminuser login from a disabled shell</p>
<p>Nov 22 23:30:41 remote_host ssh(pam_unix)[9952]: session closed for user adminuser</p>
 <p>In Debian, <b>noshell</b> is an alternative to the <b>nologin</b> shell, the latter is provided in the login package. The main differences between them is that <b>noshell</b> will not provide any information of why the access has been denied.</p>
 <h2>OPTIONS</h2>
<p>This program does not use any option.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-shells/">shells</a>(5), <a href="/docs/linux/man/1-login/">login</a>(1), <a href="/docs/linux/man/8-nologin/">nologin</a>(8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Javier Fernandez-Sanguino Peña &lt;jfs@debian.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
