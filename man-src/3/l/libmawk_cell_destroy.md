---
title: "libmawk_cell_destroy(3)"
name: "libmawk_cell_destroy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_cell_destroy/"
description: "libmawk_cell_destroy – free all memory associated with a cell"
---

<p>libmawk_cell_destroy – free all memory associated with a cell</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
void libmawk_cell_destroy(mawk_state_t *m, CELL *c);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_cell_destroy</b>() function frees all memory allocated to store a mawk cell. It is useful with some of the libmawk calls that return a newly allocated cell, such as the libmawk_call_function() call.</p>
<p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p>
 <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_call_function</b>(3libmawk).</p>
