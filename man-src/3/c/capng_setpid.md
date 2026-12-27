---
title: "capng_setpid(3)"
name: "capng_setpid"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_setpid/"
description: "capng_setpid – set working pid"
---

<p>capng_setpid – set working pid</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
void capng_setpid(int pid);</code></pre><h2>DESCRIPTION</h2>
<p>capng_setpid sets the working pid for capabilities operations. This is useful if you want to get the capabilities of a different process.</p>
 <h2>NOTES</h2>
<p>If your process calls <b>fork</b> , then the child process will still have the pid of the parent process stored in libcap-ng's internal data. It is disallowed to do any kind of setcap operations because you would be crossing process boundaries. To correct this, if your program links against pthreads, then libcap-ng will use the <b>pthread_atfork</b> function (as a weak symbol) to reset the pid information to the new process automatically. You are not required to link against pthreads. You can call <b>capng_setpid</b> and adjust the stored pid manually.</p>
 <h2>RETURN VALUE</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_get_caps_process</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
