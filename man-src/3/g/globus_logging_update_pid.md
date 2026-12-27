---

title: "globus_logging_update_pid(3)"
name: "globus_logging_update_pid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_logging_update_pid/"
description: "globus_logging.h – Debug Logging."
---

<p>globus_logging.h – Debug Logging.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_common_include.h'
#include 'globus_time.h'</code></pre><h3>Functions</h3><pre><code>void globus_logging_update_pid (void)</code></pre><h2>Detailed Description</h2>
<p>Debug Logging.</p>

 <h2>Function Documentation</h2> <h3>void globus_logging_update_pid (void )</h3>
<p>Reset the cached version of the pid used for logging. Call this after fork() to keep logging working in a child process</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
