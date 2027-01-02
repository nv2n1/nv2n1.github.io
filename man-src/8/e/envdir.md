---
title: "envdir(8)"
name: "envdir"
section: "8"
letter: "e"
url: "/docs/linux/man/8-envdir/"
description: "envdir – runs another program with environment modified according to files in a specified directory."
---

<p>envdir – runs another program with environment modified according to files in a specified directory.</p> <h2>SYNOPSIS</h2>
<pre><code>envdir d child</code></pre><h2>DESCRIPTION</h2>
<p><i>d</i> is a single argument. <i>child</i> consists of one or more arguments.</p>
<p><b>envdir</b> sets various environment variables as specified by files in the directory named <i>d</i>. It then runs <i>child</i>.</p>
<p>If <i>d</i> contains a file named <i>s</i> whose first line is <i>t</i>, <b>envdir</b> removes an environment variable named <i>s</i> if one exists, and then adds an environment variable named <i>s</i> with value <i>t</i>. The name <i>s</i> must not contain =. Spaces and tabs at the end of <i>t</i> are removed. Nulls in <i>t</i> are changed to newlines in the environment variable.</p>
<p>If the file <i>s</i> is completely empty (0 bytes long), <b>envdir</b> removes an environment variable named <i>s</i> if one exists, without adding a new variable.</p> <h2>EXIT CODES</h2>
<p><b>envdir</b> exits 111 if it has trouble reading <i>d</i>, if it runs out of memory for environment variables, or if it cannot run <i>child</i>. Otherwise its exit code is the same as that of <i>child</i>.</p> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), multilog(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
