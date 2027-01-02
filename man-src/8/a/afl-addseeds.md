---
title: "afl-addseeds(8)"
name: "afl-addseeds"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afl-addseeds/"
description: "afl-addseeds"
---

<p><b>afl-addseeds</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>Syntax: afl-addseeds -o afl-out-dir [-i seed_file_or_dir] seed_file_or_seed_dir seed_file_or_seed_dir ...</code></pre><h2>OPTIONS</h2>
<pre>Options:
  -o afl-out-dir       the output directory being used in the fuzzing campaign
  -i seed_file_or_dir  file or directory of files to add
Adds new seeds to an existing AFL++ fuzzing campaign.
</pre> <h2>AUTHOR</h2>
<p>AFL++ was written by Michal &quot;lcamtuf&quot; Zalewski and is maintained by Marc &quot;van Hauser&quot; Heuse &lt;mh@mh-sec.de&gt;, Dominik Maier &lt;domenukk@gmail.com&gt;, Andrea Fioraldi &lt;andreafioraldi@gmail.com&gt; and Heiko &quot;hexcoder-&quot; Eissfeldt &lt;heiko.eissfeldt@hexco.de&gt; The homepage of AFL++ is: https://github.com/AFLplusplus/AFLplusplus</p>
 <h2>LICENSE</h2>
<p>Apache License Version 2.0, January 2004</p>
