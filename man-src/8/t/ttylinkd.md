---
title: "ttylinkd(8)"
name: "ttylinkd"
section: "8"
letter: "t"
url: "/docs/linux/man/8-ttylinkd/"
description: "ttylinkd – TTYlink daemon for AX.25, NET/ROM, ROSE and IP."
---

<p>ttylinkd – TTYlink daemon for AX.25, NET/ROM, ROSE and IP.</p> <h2>SYNOPSIS</h2>
<pre><code>ttylinkd [-hv] [-c callsign] [-f file]</code></pre><h2>DESCRIPTION</h2>
<p><b>ttylinkd</b> is a simple daemon that allows incoming ttylink calls to be routed through to Linux's normal talkd(8) system and provides a pipe between the two.</p>
<p><b>ttylinkd</b> is usually setup to be spawned from <a href="/docs/linux/man/8-ax25d/">ax25d</a>(8) or inetd(8) but can, since version 0.03, be used on the command line, although <a href="/docs/linux/man/1-talk/">talk</a>(1) is a much better idea for interactive users.</p>
<p>Use splitscreen(1) for outgoing ttylink sessions.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-h</b></dt> 
<dd>Display some help and information on it.</dd> 
<dt><b>-c callsign</b></dt> 
<dd>Disable callsign checking and use the given callsign for a name for this end of the link.</dd> 
<dt><b>-f file</b></dt> 
<dd>Use &lt;file&gt; for the configuration file, instead of the default /etc/ax25/ttylinkd.conf</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/ttylinkd.conf the configuration file for ttylinkd</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-talk/">talk</a></b>(1), <b>splitscreen</b>(1), <b>ttylinkd.conf</b>(5), <b><a href="/docs/linux/man/8-ax25d/">ax25d</a></b>(8), <b>inetd</b>(8), <b>talkd</b>(8).</p> <h2>BUGS</h2>
<p>There is still some need for some checking of who is still logged on.</p>
<p>The daemon may hang if you disconnect from it strangely.</p>
<p>There is no real way of working out what is going on with talkd.</p>
<p>If you do not have a talk daemon going on the specified host then the program will tend to sit there and do nothing.</p> <h2>AUTHOR</h2>
<p>Craig Small VK2XLZ &lt;csmall@small.dropbear.id.au&gt;</p>
