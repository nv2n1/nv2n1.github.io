---
title: "sonar(6)"
name: "sonar"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sonar/"
description: "sonar – display a sonar scope"
---

<p>sonar – display a sonar scope</p> <h2>SYNOPSIS</h2>
<pre><code>sonar [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--ping hosts-or-subnets] [--ping-timeout int] [--delay usecs] [--speed ratio] [--sweep-size ratio] [--font-size points] [--team-a-name string] [--team-b-name string] [--team-a-count int] [--team-b-count int] [--no-dns] [--no-times] [--no-wobble] [--debug] [--fps]</code></pre><h2>DESCRIPTION</h2>
<p>This draws a sonar screen that pings (get it?) the hosts on your local network, and plots their distance (response time) from you. The three rings represent ping times of approximately 2.5, 70 and 2,000 milliseconds respectively.</p>
<p>Alternately, it can run a simulation that doesn't involve hosts.</p> <h2>OPTIONS</h2>
<p><i>sonar</i> understands the following options:</p>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--ping <i>hosts-or-subnets</i></b></dt> 
<dd>The list of things to ping, separated by commas or spaces. Elements of this list may be:</dd>
</dl> <dl> 
<dt><b>simulation</b></dt> 
<dd>Run in simulation mode instead of pinging real hosts.</dd> 
<dt><i>hostname</i></dt> 
<dd>Ping the given host.</dd> 
<dt><i>A.B.C.D</i></dt> 
<dd>Ping the given IPv4 address.</dd> 
<dt><b>subnet</b></dt> 
<dd>Ping the local subnet. On systems where we can determine the local network mask, we use that; otherwise, we assume Class C (254 hosts).</dd> 
<dt><b>subnet/<i>NN</i></b></dt> 
<dd>Ping a different-sized local subnet: e.g., <b>subnet/28</b> would ping a 4-bit subnet (the nearest 14 addresses). On systems where we can determine the local network mask, we always use that.</dd> 
<dt><i>A.B.C.D/NN</i></dt> 
<dd>Ping an arbitrary other IPv4 subnet. The address specifies the base address, and the part after the slash is how wide the subnet is. Typical values are /24 (for 254 addresses) and /28 (for 14 addresses).</dd> 
<dt><i>filename</i></dt> 
<dd>Ping the hosts listed in the given file. This file can be in the format used by <i>/etc/hosts</i>, or it can be any file that has host names as the first or second element on each line. If you use ssh, try this: <p> <br/> sonar -ping $HOME/.ssh/known_hosts</p> </dd>
</dl> <dl> 
<dt><b>--ping-timeout <i>int</i></b></dt> 
<dd>The amount of time in milliseconds the program will wait for an answer to a ping.</dd> 
<dt><b>--delay <i>int</i></b></dt> 
<dd>Delay between frames, in microseconds. Default 20000.</dd> 
<dt><b>--speed <i>ratio</i></b></dt> 
<dd>Less than 1 for slower, greater than 1 for faster. Default 1.</dd> 
<dt><b>--sweep-size <i>ratio</i></b></dt> 
<dd>How big the glowing sweep area should be. Default 0.3.</dd> 
<dt><b>--font-size <i>points</i></b></dt> 
<dd>How large the text should be. Default 10 points.</dd> 
<dt><b>--no-wobble</b></dt> 
<dd>Keep the display stationary instead of very slowly wobbling back and forth.</dd> 
<dt><b>--no-dns</b></dt> 
<dd>Do not attempt to resolve IP addresses to hostnames.</dd> 
<dt><b>--no-times</b></dt> 
<dd>Do not display ping times beneath the host names.</dd> 
<dt><b>--team-a-name <i>string</i></b></dt> 
<dd>In simulation mode, the name of team A.</dd> 
<dt><b>--team-b-name <i>string</i></b></dt> 
<dd>In simulation mode, the name of team B.</dd> 
<dt><b>--team-a-count <i>int</i></b></dt> 
<dd>In simulation mode, the number of bogies on team A.</dd> 
<dt><b>--team-b-count <i>int</i></b></dt> 
<dd>In simulation mode, the number of bogies on team B.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, polygon count, and CPU load.</dd>
</dl>
<p>In ping-mode, the display is a logarithmic scale, calibrated so that the three rings represent ping times of approximately 2.5, 70 and 2,000 milliseconds respectively.</p>
<p>This means that if any the hosts you are pinging take longer than 2 seconds to respond, they won't show up; and if you are pinging several hosts with very fast response times, they will all appear close to the center of the screen (making their names hard to read.)</p> <h2>INSTALLATION</h2>
<p>For this program to be able to ping other hosts, it must have the ability to open ICMP sockets, which requires that it be setuid root. Privileges are disavowed shortly after startup (just after connecting to the X server) so this is believed to be safe:</p>
<pre>	chown root:root sonar
	chmod u+s sonar

</pre> <h2>BUGS</h2>
<p>Does not support IPv6.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <b><a href="/docs/linux/man/8-ping/">ping</a></b>(8), <b><a href="/docs/linux/man/8-ping6/">ping6</a></b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2022 by Jamie Zawinski &lt;jwz@jwz.org&gt; <br/> Copyright © 1998 by Stephen Martin. &lt;smartin@canada.com&gt;</p>
<p>Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHORS</h2>
<p>Stephen Martin &lt;smartin@canada.com&gt;, 3-nov-1998.</p>
<p>Subnet support, etc. added by Jamie Zawinski, 17-Jul-2000.</p>
<p>Rewritten using OpenGL instead of X11 by Jamie Zawinski, 12-Aug-2008.</p>
