---
title: "samba-bgqd(8)"
name: "samba-bgqd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-samba-bgqd/"
description: "samba-bgqd – This is an internal helper program performing asynchronous printing-related tasks"
---

<p>samba-bgqd – This is an internal helper program performing asynchronous printing-related tasks</p> <h2>SYNOPSIS</h2>
<pre><code>samba-bgqd [-D|--daemon] [-i|--interactive] [-F|--foreground]
    [--no-process-group] [-d &lt;debug level&gt;] [--debug-stdout]
    [--configfile=&lt;configuration file&gt;]
    [--option=&lt;name&gt;=&lt;value&gt;]
    [-l|--log-basename &lt;log directory&gt;]
    [--ready-signal-fd &lt;fd&gt;]
  [--parent-watch-fd &lt;fd&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>samba-bgqd is not intended to be invoked directly by users.</p>
<p>Likewise, while samba-bgqd is also not intended to be run manually by system administrators, on systems with a large number of printers configured via CUPS, it is recommended to run samba-bgqd as a systemd service to improve performance and responsiveness of printing operations.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-smbd/">smbd</a></b>(8), and <b>smb.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
