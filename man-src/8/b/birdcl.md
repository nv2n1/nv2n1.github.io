---
title: "birdcl(8)"
name: "birdcl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-birdcl/"
description: "bird – BIRD Internet Routing Daemon birdc – BIRD Internet Routing Daemon remote control birdcl - BIRD Internet Routing Daemon remote control light"
---

<p>bird – BIRD Internet Routing Daemon <br/> birdc - BIRD Internet Routing Daemon remote control <br/> birdcl - BIRD Internet Routing Daemon remote control light</p> <h2>SYNOPSIS</h2>
<p>bird [-c config-file] [-d] [-D debug-file] [-f] [-g group] [-l] [-p] [-P pid-file] [-R] [-s control-socket] [-u user]</p><p>birdc [-l] [-r] [-s control-socket] [-v]</p><p>birdcl [-l] [-r] [-s control-socket] [-v]</p><h2>DESCRIPTION</h2>
<p><b>bird</b> is an Internet Routing Daemon. That is, it sends and receives messages using different protocols in order to discover and exchange routing information with other routing daemons present on the same network. It is able to talk the most widely known routing protocols (such as BGPv4, RIPv2, OSPFv2 and OSPFv3), both on IPv4 and IPv6 and it features a very powerful language for route filtering.</p>
<p><b>birdc</b> is a remote control for <b>bird</b>. While <b>bird</b> is running, the system administrator can connect to it using <b>birdc</b>, to inspect its internal status and reconfigure it. The two processes use a Unix socket to communicate. Once started, <b>bird</b> will give access to an interactive shell: commands can be completed with TAB and help can be requested by pressing the key `?'. More documentation on the available commands can be found on the website, see below.</p>
<p><b>birdcl</b> is a light version of <b>birdc</b> remote control for <b>bird</b> without readline/ncurses support. TAB completion isn't available.</p> <h2>OPTIONS</h2>
<p>The <b>bird</b> accepts these options:</p>
<p><b>-c </b><b></b><i>config-file</i></p>
<p>Use given configuration file instead of the default /etc/bird/bird.conf.</p>
<p><b>-d</b></p>
<p>Enable debug messages to stderr, and run bird in foreground.</p>
<p><b>-D </b><b></b><i>debug-file</i></p>
<p>Enable debug messages to given file.</p>
<p><b>-f</b></p>
<p>Run bird in foreground.</p>
<p><b>-g </b><b></b><i>group</i></p>
<p>Run bird with given group ID.</p>
<p><b>--help</b></p>
<p>Display command-line options to bird.</p>
<p><b>-l</b></p>
<p>Look for a configuration file and a communication socket in the current working directory instead of in default system locations. However, paths specified by options <b>-c</b>, <b>-s</b> have higher priority.</p>
<p><b>-p</b></p>
<p>Just parse the config file and exit. Return value is zero if the config file is valid, nonzero if there are some errors.</p>
<p><b>-P </b><b></b><i>pid-file</i></p>
<p>Create a PID file with given filename.</p>
<p><b>-R</b></p>
<p>Apply graceful restart recovery after start.</p>
<p><b>-s </b><b></b><i>control-socket</i></p>
<p>Use given filename for a socket for communications with the client (remote control), default is /run/bird/bird.ctl.</p>
<p><b>-u </b><b></b><i>user</i></p>
<p>Drop privileges and run as given user instead of root. The bird would keep CAP_NET_ADMIN and other network-related capabilities necessary for its function.</p>
<p><b>--version</b></p>
<p>Display bird version.</p>
<p><b>birdc</b> and <b>birdcl</b> accept these options:</p>
<p><b>-l</b></p>
<p>Look for a communication socket in the current working directory.</p>
<p><b>-r</b></p>
<p>Run <b>birdc</b> in restricted mode: only the `show ...' commands are allowed.</p>
<p><b>-s </b><b></b><i>control-socket</i></p>
<p>Use given filename for a socket for communications with the server, default is /run/bird/bird.ctl.</p>
<p><b>-v</b></p>
<p>Numeric return codes are dumped along with messages, making them easily parsable by a program. See the programmer's documentation for information about their meanings.</p> <h2>FILES</h2>
<p>/etc/bird/bird.conf</p>
<p>The system-wide configuration file to control the behaviour of bird. See the website for more documentation.</p> <h2>SEE ALSO</h2>
<p>More documentation can be found on the website: https://bird.nic.cz/.</p> <h2>AUTHORS</h2>
<p><b>Giovanni Mascellani</b> &lt;mascellani@poisson.phc.unipi.it&gt;</p>
<p>Wrote this manpage for the Debian system.</p>
<p><b>Jakub Ruička</b> &lt;jru@debian.org&gt;</p>
<p>Updated this manpage for birdcl.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Giovanni Mascellani <br/> Copyright © 2022 Jakub Ruička <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
