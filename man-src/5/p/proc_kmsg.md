---
title: "proc_kmsg(5)"
name: "proc_kmsg"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_kmsg/"
description: "/proc/kmsg – kernel messages"
---

<p>/proc/kmsg – kernel messages</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/kmsg</i></dt> 
<dd>This file can be used instead of the <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) system call to read kernel messages. A process must have superuser privileges to read this file, and only one process should read this file. This file should not be read if a syslog process is running which uses the <b><a href="/docs/linux/man/2-syslog/">syslog</a></b>(2) system call facility to log kernel messages.</dd>
<dd>Information in this file is retrieved with the <b><a href="/docs/linux/man/1-dmesg/">dmesg</a></b>(1) program.</dd></dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
