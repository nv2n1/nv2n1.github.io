---
title: "laurel2audit(8)"
name: "laurel2audit"
section: "8"
letter: "l"
url: "/docs/linux/man/8-laurel2audit/"
description: "laurel2audit(8) – transform Laurel logs to back to original Linux Audit format"
---

<p>laurel2audit(8) – transform Laurel logs to back to original Linux Audit format</p> <h2>SYNOPSIS</h2>
<p>This is a simple filter that reads logs written by laurel(8) and outputs Linux Audit logs that the audit tools and laurel itself should be able to digest.</p><h2>NOTES</h2>
<p>“Enriched” (i.e. ALL_CAPS) keys in audit records are discarded.</p>
<p>EXECVE records are output on one, possibly very long, line.</p>
<p>If laurel has transformed EXECVE argument lists to single strings (ARGV_STR), that transformation may have been lossy: There is no way to discern space characters as gaps between arguments from space characters as part of individual arguments.</p>
<p>An end-of-event (EOE) marker is output for every event. This marker is not part of the original audit.log file, but it has originally been transmitted by the kernel and is passed by <a href="/docs/linux/man/8-auditd/">auditd</a>(8) to plugins.</p> <h2>BUGS</h2>
<ul> <li>URL-encoded single bytes within strings are not yet handled.</li> <li>Possibly more.</li>
</ul> <h2>SEE ALSO</h2>
<p>laurel(8), <a href="/docs/linux/man/8-aulast/">aulast</a>(8), <a href="/docs/linux/man/8-aulastlog/">aulastlog</a>(8), <a href="/docs/linux/man/8-aureport/">aureport</a>(8), <a href="/docs/linux/man/8-ausearch/">ausearch</a>(8), <a href="/docs/linux/man/8-ausyscall/">ausyscall</a>(8), <a href="/docs/linux/man/8-auvirt/">auvirt</a>(8)</p> <h2>AUTHORS</h2>
<dl> 
<dt>•</dt> 
<dd>Hilko Bengen &lt;<a href="mailto:bengen@hilluzination.de">bengen@hilluzination.de</a>&gt;</dd>
</dl>
