---
title: "quota_nld(8)"
name: "quota_nld"
section: "8"
letter: "q"
url: "/docs/linux/man/8-quota_nld/"
description: "quota_nld – quota netlink message daemon"
---

<p>quota_nld – quota netlink message daemon</p> <h2>SYNOPSIS</h2>
<pre><code>quota_nld [[ -D | -C ][ -F ][ -b ]]</code></pre><h2>DESCRIPTION</h2>
<p><b>quota_nld</b> listens on netlink socket and processes received quota warnings. By default <b>quota_nld</b> forwards warning messages to both the system's DBUS (so that the desktop manager can display a dialog) and the last-accessed terminal of the user to whom each warning is directed. Either of these destinations can be disabled with the <b>-D</b> and <b>-C</b> options, respectively.</p>
<p>In the case of the user's terminal, quota messages about falling below the hard and soft limits are not sent unless the <b>-b</b> option is specified. In the case of the DBUS, all quota messages are sent.</p>
<p>Note, that you have to enable the kernel support for sending quota messages over netlink (in Filesystems-&gt;Quota menu).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of quota tools and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a usage message and exit.</dd> 
<dt><b>-D, --no-dbus</b></dt> 
<dd>Do not forward quota warnings to DBUS.</dd> 
<dt><b>-C, --no-console</b></dt> 
<dd>Do not print quota warnings to the user's last-accessed terminal.</dd> 
<dt><b>-b, --print-below</b></dt> 
<dd>If quota warnings are printed to users' terminals, include messages about falling below their hard and soft limits.</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Run daemon in foreground (may be useful for debugging purposes).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/7-netlink/">netlink</a></b>(7), <b>dbus.freedesktop.org</b></p>
