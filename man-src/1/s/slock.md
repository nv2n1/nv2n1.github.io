---
title: "slock(1)"
name: "slock"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slock/"
description: "slock – simple X screen locker"
---

<p><code>slock</code> – simple X screen locker</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>slock</code></td> <td>[<code>-v</code>] [<var>cmd</var> [<var>arg ...</var>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>slock</code> is a simple X screen locker. If provided, <var>cmd</var> is executed after the screen has been locked.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print version information to stdout and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>slock</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>$ <code>slock</code> /usr/sbin/s2ram</p> <h2>SECURITY CONSIDERATIONS</h2>
<p>To make sure a locked screen can not be bypassed by switching VTs or killing the X server with Ctrl+Alt+Backspace, it is recommended to disable both in <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5) for maximum security:</p> <pre>Section &quot;ServerFlags&quot;
	Option &quot;DontVTSwitch&quot; &quot;True&quot;
	Option &quot;DontZap&quot;      &quot;True&quot;
EndSection</pre> <h2>CUSTOMIZATION</h2>
<p><code>slock</code> can be customized by creating a custom config.h from config.def.h and (re)compiling the source code. This keeps it fast, secure and simple.</p>
