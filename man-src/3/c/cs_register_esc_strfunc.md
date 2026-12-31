---

title: "cs_register_esc_strfunc(3)"
name: "cs_register_esc_strfunc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cs_register_esc_strfunc/"
description: "cs_register_esc_strfunc – cs_register_strfunc with escaping context"
---

<p>cs_register_esc_strfunc – cs_register_strfunc with escaping context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cs/cs.h&gt;
NEOERR *cs_register_esc_strfunc(CSPARSE *parse, char *funcname,
                                CSSTRFUNC str_func);</code></pre><h2>ARGUMENTS</h2>
<p>parse - a pointer to a CSPARSE structure initialized with cs_init() <br/> funcname - the name for the CS function call <br/> Note that registering a duplicate funcname will <br/> raise a NERR_DUPLICATE error <br/> str_func - a CSSTRFUNC not-callback</p>
 <h2>DESCRIPTION</h2>
<p>cs_register_esc_strfunc functions exactly as cs_register_strfunc except that it changes the evaluation escaping context to disable default escaping.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cs_dump/">cs_dump</a></b>(3), <b><a href="/docs/linux/man/3-cs_destroy/">cs_destroy</a></b>(3), <b><a href="/docs/linux/man/3-cs_render/">cs_render</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_esc_strfunc/">cs_register_esc_strfunc</a></b>(3), <b>cs_arg_parsev</b>(3), <b><a href="/docs/linux/man/3-cs_register_fileload/">cs_register_fileload</a></b>(3), <b><a href="/docs/linux/man/3-cs_init/">cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_strfunc/">cs_register_strfunc</a></b>(3), <b>cs_arg_parse</b>(3), <b><a href="/docs/linux/man/3-cs_parse_string/">cs_parse_string</a></b>(3), <b><a href="/docs/linux/man/3-cs_parse_file/">cs_parse_file</a></b>(3), <b>=</b>(3), <b>cs_register_function</b></p>
