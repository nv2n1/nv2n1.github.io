---

title: "cs_dump(3)"
name: "cs_dump"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cs_dump/"
description: "cs_dump – dump the cs parse tree"
---

<p>cs_dump – dump the cs parse tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cs/cs.h&gt;
NEOERR *cs_dump (CSPARSE *parse, void *ctx, CSOUTFUNC cb);</code></pre><h2>ARGUMENTS</h2>
<p>parse - the CSPARSE structure created with cs_init <br/> ctx - user data to be passed to the CSOUTFUNC <br/> cb - a CSOUTFUNC callback</p>
 <h2>DESCRIPTION</h2>
<p>cs_dump will dump the CS parse tree in the parse struct. This can be useful for debugging your templates. This function also uses the CSOUTFUNC callback to display the parse tree.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cs_dump/">cs_dump</a></b>(3), <b><a href="/docs/linux/man/3-cs_destroy/">cs_destroy</a></b>(3), <b><a href="/docs/linux/man/3-cs_render/">cs_render</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_esc_strfunc/">cs_register_esc_strfunc</a></b>(3), <b>cs_arg_parsev</b>(3), <b><a href="/docs/linux/man/3-cs_register_fileload/">cs_register_fileload</a></b>(3), <b><a href="/docs/linux/man/3-cs_init/">cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_strfunc/">cs_register_strfunc</a></b>(3), <b>cs_arg_parse</b>(3), <b><a href="/docs/linux/man/3-cs_parse_string/">cs_parse_string</a></b>(3), <b><a href="/docs/linux/man/3-cs_parse_file/">cs_parse_file</a></b>(3), <b>=</b>(3), <b>cs_register_function</b></p>
