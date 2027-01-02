---
title: "ssh-proxy-ice-srv(1)"
name: "ssh-proxy-ice-srv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-proxy-ice-srv/"
description: "ssh-proxy-ice-srv – program to accepts connections from ssh-proxy-ice-cli"
---

<p>ssh-proxy-ice-srv – program to accepts connections from ssh-proxy-ice-cli</p> <h2>SYNOPSIS</h2>
<p>ssh-proxy-ice-srv [{-s | --gsocket-secret} SECRET] [{-d | --addr} SSH SERVER ADDR] [{-p | --port} SSH SERVER PORT] [--stun-server-addr=STUN SERVER ADDR] [--stun-server-port=STUN SERVER PORT] [--upnp= {yes | no}]</p><p>ssh-proxy-ice-srv [{-h | --help}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ssh-proxy-ice-srv</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>ssh-proxy-ice-srv</b> is a program that accepts a connection from ssh-proxy-ice-cli which shares the same gsocket secret.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes ('-'). A summary of options is included below.</p>
<p><b>-s </b><b></b><i>SECRET</i>, <b>--gsocket-secret=</b><b></b><i>SECRET</i></p>
<p>set GSocket secret, have to be same between clients and server</p>
<p><b>-d </b><b></b><i>SSH SERVER ADDR</i>, <b>--addr=</b><b></b><i>SSH SERVER ADDR</i></p>
<p>SSH Server address</p>
<p><b>-p </b><b></b><i>SSH SERVER PORT</i>, <b>--port=</b><b></b><i>SSH SERVER PORT</i></p>
<p>SSH Server port</p>
<p><b>--stun-server-addr=</b><b></b><i>STUN server address</i></p>
<p>STUN server address</p>
<p><b>--stun-server-port=</b><b></b><i>STUN server port</i></p>
<p>STUN server port</p>
<p><b>--upnp=</b><b></b><i>yes|no</i></p>
<p>Use UPNP or not. By default it is yes.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p> <h2>ENVIRONMENT</h2>
<p><b>G_MESSAGES_DEBUG</b></p>
<p>When debugging, this environment must be set to be able to get verbosed output.</p> <h2>BUGS</h2>
<p>The program is currently limited to only work with the gs-netcat command.</p>
<p>The upstreams BTS can be found at <b>https://gitlab.com/grandpaul/ssh-proxy-ice-gsocket/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>ssh-proxy-ice-cli</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2025 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the Lesser GNU General Public License can be found in /usr/share/common-licenses/LGPL-2.1.</p>
