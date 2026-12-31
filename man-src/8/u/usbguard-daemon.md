---
title: "usbguard-daemon(8)"
name: "usbguard-daemon"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usbguard-daemon/"
description: "usbguard-daemon – USBGuard daemon"
---

<p>usbguard-daemon – USBGuard daemon</p> <h2>SYNOPSIS</h2>
<pre><code>usbguard-daemon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>usbguard-daemon</b> is the main component of the USBGuard software framework. It runs as a service in the background and enforces the USB device authorization policy for all USB devices. The policy is defined by a set of rules using a rule language described in <b><a href="/docs/linux/man/5-usbguard-rules-conf/">usbguard-rules.conf</a></b>(5). The policy and the authorization state of USB devices can be modified during runtime using the <b><a href="/docs/linux/man/1-usbguard/">usbguard</a></b>(1) tool.</p> <h2>OPTIONS</h2>
<p><b>-d</b></p>
<p>Enable debugging messages in the log.</p>
<p><b>-f</b></p>
<p>Enable classical daemon behavior (fork at start, sysV compliant).</p>
<p><b>-s</b></p>
<p>Log to syslog.</p>
<p><b>-k</b></p>
<p>Log to console. (default)</p>
<p><b>-K</b></p>
<p>Disable Logging to console.</p>
<p><b>-l</b> <i>path</i></p>
<p>Log to a file at <i>path</i>.</p>
<p><b>-p</b> <i>path</i></p>
<p>Write PID to a file at <i>path</i> (default: <i>/var/run/usbguard.pid</i>).</p>
<p><b>-c</b> <i>path</i></p>
<p>Load configuration from a file at <i>path</i> (default: <i>/etc/usbguard/usbguard-daemon.conf</i>).</p>
<p><b>-P</b></p>
<p>Disable permissions check on conf and policy files (default: <i>/etc/usbguard/usbguard-daemon.conf</i>).</p>
<p><b>-C</b></p>
<p>Drop capabilities to limit privileges of the process.</p>
<p><b>-W</b></p>
<p>Use a seccomp allowlist to limit available syscalls to the process.</p>
<p><b>-h</b></p>
<p>Show the help/usage screen.</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>The daemon provides the USBGuard public IPC interface. Depending on your distribution defaults, the access to this interface is limited to a certain group or a specific user only. Please refer to the <a href="/docs/linux/man/5-usbguard-daemon-conf/">usbguard-daemon.conf</a>(5) man page for more information on how to configure the ACL correctly. <b>Do not leave the ACL unconfigured as that will expose the IPC interface to all local users. That will allow them to manipulate the authorization state of USB devices and modify the USBGuard policy</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-usbguard-daemon-conf/">usbguard-daemon.conf</a>(5), <a href="/docs/linux/man/5-usbguard-rules-conf/">usbguard-rules.conf</a>(5), <a href="/docs/linux/man/1-usbguard/">usbguard</a>(1)</p> <h2>BUGS</h2>
<p>If you find a bug in this software or if you’d like to request a feature to be implemented, please file a ticket at https://github.com/USBGuard/usbguard/issues/new.</p> <h2>AUTHOR</h2>
<p>USBGuard was originally written by Daniel Kopeček. Many people have contributed to it.</p> <h2>RESOURCES</h2>
<p>Main web site: https://usbguard.github.io/</p> <h2>COPYING</h2>
<p>License GPLv2+: GNU GPL version 2 or later http://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
