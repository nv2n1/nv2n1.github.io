---
title: "unhide-tcp(8)"
name: "unhide-tcp"
section: "8"
letter: "u"
url: "/docs/linux/man/8-unhide-tcp/"
description: "unhide-tcp – forensic tool to find hidden TCP/UDP ports"
---

<p>unhide-tcp – forensic tool to find hidden TCP/UDP ports</p> <h2>SYNOPSIS</h2>
<pre><code>unhide-tcp [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>unhide-tcp</b> is a forensic tool that identifies TCP/UDP ports that are listening but are not listed by /sbin/ss (or alternatively by /bin/netstat) through brute forcing of all TCP/UDP ports available. <br/> Note1 : On FreeBSD ans OpenBSD, netstat is always used as iproute2 doesn't exist on these OS. In addition, on FreeBSD, sockstat is used instead of fuser. Note2 : If iproute2 is not available on the system, option -n or -s SHOULD be given on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h --help</b></dt> 
<dd>Display help</dd> 
<dt><b>--brief</b></dt> 
<dd>Don't display warning messages, that's the default behavior.</dd> 
<dt><b>-f --fuser</b></dt> 
<dd>Display fuser output (if available) for the hidden port On FreeBSD, instead of fuser command, displays the output of the sockstat command for the hidden port.</dd> 
<dt><b>-l --lsof</b></dt> 
<dd>Display lsof output (if available) for the hidden port</dd> 
<dt><b>-n --netstat</b></dt> 
<dd>Use /bin/netstat instead of /sbin/ss. On system with many opened ports, this can slow down the test dramatically.</dd> 
<dt><b>-s --server</b></dt> 
<dd>Use a very quick strategy of scanning. On system with a lot of opened ports, it is hundreds times faster than ss method and ten thousands times faster than netstat method.</dd> 
<dt><b>-o --log</b></dt> 
<dd>Write a log file (unhide-tcp-AAAA-MM-DD.log) in the current directory.</dd> 
<dt><b>-V --version</b></dt> 
<dd>Show version and exit</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Be verbose, display warning message (default : don't display). This option may be repeated more than once.</dd>
</dl> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if no hidden port is found,</dd> 
<dt>4</dt> 
<dd>if one or more hidden TCP port(s) is(are) found,</dd> 
<dt>8</dt> 
<dd>if one or more hidden UDP port(s) is(are) found,</dd> 
<dt>12</dt> 
<dd>if one or more hidden TCP and UDP ports are found.</dd>
</dl> <h2>BUGS</h2>
<p>Report <b>unhide-tcp</b> bugs on the bug tracker on GitHub (https://github.com/YJesus/Unhide/issues)</p> <h2>SEE ALSO</h2>
<p>unhide (8).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Francois Marier (francois@debian.org) and Patrick Gouin (patrickg.github@free.fr). <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 or any later version published by the Free Software Foundation.</p> <h2>LICENSE</h2>
<p>License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
