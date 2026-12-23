---
title: "proc_sysvipc(5)"
name: "proc_sysvipc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-proc_sysvipc/"
description: "/proc/sysvipc/ – System V IPC"
---

<p>/proc/sysvipc/ – System V IPC</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>/proc/sysvipc/</i></dt> 
<dd>Subdirectory containing the pseudo-files <i>msg</i>, <i>sem</i> and <i>shm</i>. These files list the System V Interprocess Communication (IPC) objects (respectively: message queues, semaphores, and shared memory) that currently exist on the system, providing similar information to that available via <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1). These files have headers and are formatted (one IPC object per line) for easy understanding. <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7) provides further background on the information shown by these files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
