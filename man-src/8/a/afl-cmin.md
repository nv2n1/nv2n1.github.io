---
title: "afl-cmin(8)"
name: "afl-cmin"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afl-cmin/"
description: "afl-cmin"
---

<p><b>afl-cmin</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>Hint: install python module "tqdm" to show progress bar</code></pre><h2>OPTIONS</h2>
<pre>usage: afl-cmin.py [-h] -i dir -o dir [-f file] [-m megs] [-t msec] [-O] [-Q]
                   [-U] [-X] [--crash-dir dir] [-A] [-C] [-e] [-T WORKERS]
                   [--as_queue] [--no-dedup] [--debug]
                   /path/to/target_app [args ...]
positional arguments:
  /path/to/target_app
  args
options:
  -h, --help           show this help message and exit
Required parameters:
  -i dir               input directory with the starting corpus
  -o dir               output directory for minimized files
Execution control settings:
  -f file              location read by the fuzzed program (stdin)
  -m megs              memory limit for child process (default: none)
  -t msec              timeout for each run (default: 5000)
  -O                   use binary-only instrumentation (FRIDA mode)
  -Q                   use binary-only instrumentation (QEMU mode)
  -U                   use unicorn-based instrumentation (Unicorn mode)
  -X                   use Nyx mode
Minimization settings:
  --crash-dir dir      move crashes to a separate dir, always deduplicated
  -A                   allow crashes and timeouts (not recommended)
  -C                   keep crashing inputs, reject everything else
  -e                   solve for edge coverage only, ignore hit counts
Misc:
  -T WORKERS           number of concurrent worker (default: 1)
  --as_queue           output file name like &quot;id:000000,hash:value&quot;
  --no-dedup           skip deduplication step for corpus files
  --debug
</pre> <h2>AUTHOR</h2>
<p>AFL++ was written by Michal &quot;lcamtuf&quot; Zalewski and is maintained by Marc &quot;van Hauser&quot; Heuse &lt;mh@mh-sec.de&gt;, Dominik Maier &lt;domenukk@gmail.com&gt;, Andrea Fioraldi &lt;andreafioraldi@gmail.com&gt; and Heiko &quot;hexcoder-&quot; Eissfeldt &lt;heiko.eissfeldt@hexco.de&gt; The homepage of AFL++ is: https://github.com/AFLplusplus/AFLplusplus</p>
 <h2>LICENSE</h2>
<p>Apache License Version 2.0, January 2004</p>
