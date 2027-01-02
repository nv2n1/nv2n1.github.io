---
title: "libmawk_append_input(3)"
name: "libmawk_append_input"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_append_input/"
description: "libmawk_append_input – append a string to an input buffer"
---

<p>libmawk_append_input – append a string to an input buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
void libmawk_append_input(mawk_state_t *m, const char *input_str);
void libmawk_append_ninput(mawk_state_t *m, const char *input, intlen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_append_input</b>() and <b>libmawk_append_ninput</b>() functions allow the application to fill the input buffer of a libmawk context. No record separator is appended, only the bytes donated by input_str or input, thus it is possible to append partial records. Appending to the input doesn't have the side effect of any script being run. There may be multiple libmawk_append_input() calls before a call to libmawk_run_main(). The latter all is used to let the script process the input buffer.</p>
<p>The only difference between the two calls are the input format: <b>libmawk_append_input</b>() expects a nul-terminated string, whereas <b>libmawk_append_ninput</b>() takes an arbitrary binary data and its length.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_run_main</b>(3libmawk).</p>
