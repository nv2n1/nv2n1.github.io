---

title: "cs_parse_string(3)"
name: "cs_parse_string"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cs_parse_string/"
description: "cs_parse_string – parse a CS template string"
---

<p>cs_parse_string – parse a CS template string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cs/cs.h&gt;
NEOERR *cs_parse_string (CSPARSE *parse, char *buf, size_t blen);</code></pre><h2>ARGUMENTS</h2>
<p>parse - a CSPARSE structure created with cs_init <br/> buf - the string to parse. Embedded NULLs are not currently <br/> supported <br/> blen - the length of the string</p>
 <h2>DESCRIPTION</h2>
<p>cs_parse_string parses a string. The string is modified, and internal references are kept by the parse tree. For this reason, ownership of the string is transfered to the CS system, and the string will be free'd when cs_destroy() is called. The parse information will be appended to the current parse tree. During parse, the only HDF variables which are evaluated are those used in evar or include statements.</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cs_dump/">cs_dump</a></b>(3), <b><a href="/docs/linux/man/3-cs_destroy/">cs_destroy</a></b>(3), <b><a href="/docs/linux/man/3-cs_render/">cs_render</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_esc_strfunc/">cs_register_esc_strfunc</a></b>(3), <b>cs_arg_parsev</b>(3), <b><a href="/docs/linux/man/3-cs_register_fileload/">cs_register_fileload</a></b>(3), <b><a href="/docs/linux/man/3-cs_init/">cs_init</a></b>(3), <b><a href="/docs/linux/man/3-cs_register_strfunc/">cs_register_strfunc</a></b>(3), <b>cs_arg_parse</b>(3), <b><a href="/docs/linux/man/3-cs_parse_string/">cs_parse_string</a></b>(3), <b><a href="/docs/linux/man/3-cs_parse_file/">cs_parse_file</a></b>(3), <b>=</b>(3), <b>cs_register_function</b></p>
