---
title: "capng_get_caps_process(3)"
name: "capng_get_caps_process"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_get_caps_process/"
description: "capng_get_caps_process – get the capabilities from a process"
---

<p>capng_get_caps_process – get the capabilities from a process</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
int capng_get_caps_process(void);</code></pre><h2>DESCRIPTION</h2>
<p>capng_get_caps_process will get the capabilities and bounding set of the pid stored inside libcap-ng's state table. The default is the pid of the running process. This can be changed by using the capng_setpid function.</p>
 <h2>RETURN VALUE</h2>
<p>This returns 0 on success and -1 on failure.</p>
 <h2>NOTES</h2>
<p>If you are doing multi-threaded programming, calling this function will only get capabilities on the calling thread. If you want to get overall capabilities for a multi-threaded process, you can only do that before creating any threads. Afterwards, threads may be able to independently set capabilities.</p>
<p>capng_get_caps_process needs a mounted /proc to read the current bounding set, otherwise it will fail.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_setpid</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
