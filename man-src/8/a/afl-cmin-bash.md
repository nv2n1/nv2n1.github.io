---
title: "afl-cmin.bash(8)"
name: "afl-cmin-bash"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afl-cmin-bash/"
description: "afl-cmin.bash"
---

<p><b>afl-cmin.bash</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: ./afl-cmin.bash [ options ] -- /path/to/target_app [ ... ]</code></pre><h2>OPTIONS</h2>
<pre>Required parameters:
  -i dir        - input directory with the starting corpus
  -o dir        - output directory for minimized files
Execution control settings:
  -T tasks      - how many parallel processes to create (default=1, &quot;all&quot;=nproc)
  -f file       - location read by the fuzzed program (default: stdin)
  -m megs       - memory limit for child process (default=none MB)
  -t msec       - run time limit for child process (default: 5000ms)
  -O            - use binary-only instrumentation (FRIDA mode)
  -Q            - use binary-only instrumentation (QEMU mode)
  -U            - use unicorn-based instrumentation (Unicorn mode)
  -X            - use Nyx mode
  
Minimization settings:
  -A            - allow crashing and timeout inputs
  -C            - keep crashing inputs, reject everything else
  -e            - solve for edge coverage only, ignore hit counts
For additional tips, please consult README.md.
This script cannot read filenames that end with a space ' '.
Environment variables used:
AFL_KEEP_TRACES: leave the temporary &lt;out_dir&gt;.traces directory
AFL_NO_FORKSRV: run target via execve instead of using the forkserver
AFL_PATH: last resort location to find the afl-showmap binary
AFL_SKIP_BIN_CHECK: skip check for target binary
AFL_CUSTOM_MUTATOR_LIBRARY: custom mutator library (post_process and send)
AFL_PYTHON_MODULE: custom mutator library (post_process and send)
</pre> <h2>AUTHOR</h2>
<p>AFL++ was written by Michal &quot;lcamtuf&quot; Zalewski and is maintained by Marc &quot;van Hauser&quot; Heuse &lt;mh@mh-sec.de&gt;, Dominik Maier &lt;domenukk@gmail.com&gt;, Andrea Fioraldi &lt;andreafioraldi@gmail.com&gt; and Heiko &quot;hexcoder-&quot; Eissfeldt &lt;heiko.eissfeldt@hexco.de&gt; The homepage of AFL++ is: https://github.com/AFLplusplus/AFLplusplus</p>
 <h2>LICENSE</h2>
<p>Apache License Version 2.0, January 2004</p>
