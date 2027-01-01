---
title: "procdesc(4)"
name: "procdesc"
section: "4"
letter: "p"
url: "/docs/linux/man/4-procdesc/"
description: "procdesc – process descriptor facility"
---

<p><code>procdesc</code> – process descriptor facility</p> <h2>DESCRIPTION</h2>
<p><code>procdesc</code> is a file-descriptor-oriented interface to process signalling and control, which supplements historic UNIX <a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-kill/">kill</a>(2), and <a href="/docs/linux/man/2-wait4/">wait4</a>(2) primitives with new system calls such as <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-pdkill/">pdkill</a>(2), and pdwait4(2). <code>procdesc</code> is designed for use with capsicum(4), replacing process identifiers with capability-oriented references. However, it can also be used independently of capsicum(4), displacing PIDs, which may otherwise suffer from race conditions. Given a process descriptor, it is possible to query its conventional PID using <a href="/docs/linux/man/2-pdgetpid/">pdgetpid</a>(2).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-kill/">kill</a>(2), <a href="/docs/linux/man/2-pdfork/">pdfork</a>(2), <a href="/docs/linux/man/2-pdgetpid/">pdgetpid</a>(2), <a href="/docs/linux/man/2-pdkill/">pdkill</a>(2), pdwait4(2), <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2), <a href="/docs/linux/man/2-wait4/">wait4</a>(2), capsicum(4)</p> <h2>HISTORY</h2>
<p><code>procdesc</code> first appeared in FreeBSD 9.0, and was developed at the University of Cambridge.</p> <h2>AUTHORS</h2>
<p><code>procdesc</code> was developed by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt; and Jonathan Anderson &lt;<a href="mailto:jonathan@FreeBSD.org">jonathan@FreeBSD.org</a>&gt; at the University of Cambridge, and Ben Laurie &lt;<a href="mailto:benl@FreeBSD.org">benl@FreeBSD.org</a>&gt; and Kris Kennaway &lt;<a href="mailto:kris@FreeBSD.org">kris@FreeBSD.org</a>&gt; at Google, Inc.</p>
