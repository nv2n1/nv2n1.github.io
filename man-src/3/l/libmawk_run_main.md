---
title: "libmawk_run_main(3)"
name: "libmawk_run_main"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_run_main/"
description: "libmawk_run_main – run main parts of a script"
---

<p>libmawk_run_main – run main parts of a script</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
void libmawk_run_main(mawk_state_t *m);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_run_main</b>() attempts to take and parse the next input record and runs all main parts of the script that matches. If there are multiple full records in the input buffer, the process repeats until the buffer becomes empty or contains a partial record. If there is no full record in the buffer, the call returns with nothing done. The call itself never blocks, but the script may. The input buffer may be filled using the libmawk_append_input() call.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_append_input</b>(3libmawk),</p>
