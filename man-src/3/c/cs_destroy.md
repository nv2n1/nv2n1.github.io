---

title: "cs_destroy(3)"
name: "cs_destroy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cs_destroy/"
description: "cs_destroy – clean up and dealloc a parse tree"
---

<p>cs_destroy – clean up and dealloc a parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cs/cs.h&gt;
void cs_destroy (CSPARSE **parse);</code></pre><h2>ARGUMENTS</h2>
<p>parse - a pointer to a parse structure.</p>
 <h2>DESCRIPTION</h2>
<p>cs_destroy will clean up all the memory associated with a CSPARSE structure, including strings passed to cs_parse_string. This does not clean up any memory allocated by your own CSOUTFUNC or the HDF data structure passed to cs_init. It is safe to call this with a NULL pointer, and it will leave parse NULL as well (ie, it can be called more than once on the same var)</p>
 <h2>RETURN VALUE</h2>
<p>parse - will be NULL</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cs_dump/">cs_dump</a></b>(3), <b><a href="/docs/linux/man/3-cs_destroy/">cs_destroy</a></b>(3), <b><a href="/docs/linux/man/3-cs_render/">cs_render</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_esc_strfunc/">cs_register_esc_strfunc</a></b>(3), <b>cs_arg_parsev</b>(3), <b><a href="/docs/linux/man/3-cs_register_fileload/">cs_register_fileload</a></b>(3), <b><a href="/docs/linux/man/3-cs_init/">cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_strfunc/">cs_register_strfunc</a></b>(3), <b>cs_arg_parse</b>(3), <b><a href="/docs/linux/man/3-cs_parse_string/">cs_parse_string</a></b>(3), <b><a href="/docs/linux/man/3-cs_parse_file/">cs_parse_file</a></b>(3), <b>=</b>(3), <b>cs_register_function</b></p>
