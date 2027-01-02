---
title: "tickit_stringpos_limit_bytes(3)"
name: "tickit_stringpos_limit_bytes"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_stringpos_limit_bytes/"
description: "tickit_stringpos_limit_... – set limit fields in string position counters"
---

<p>tickit_stringpos_limit_... – set limit fields in string position counters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_stringpos_limit_bytes(TickitStringPos *pos, size_t bytes);
void tickit_stringpos_limit_codepoints(TickitStringPos *pos, int codepoints);
void tickit_stringpos_limit_graphemes(TickitStringPos *pos, int graphemes);
void tickit_stringpos_limit_columns(TickitStringPos *pos, int columns);
void tickit_stringpos_limit_none(TickitStringPos *pos);
#define INIT_TICKIT_STRINGPOS_LIMIT_BYTES(bytes)
#define INIT_TICKIT_STRINGPOS_LIMIT_CODEPOINTS(codepoints)
#define INIT_TICKIT_STRINGPOS_LIMIT_GRAPHEMES(grahpemes)
#define INIT_TICKIT_STRINGPOS_LIMIT_COLUMNS(columns)
#define INIT_TICKIT_STRINGPOS_LIMIT_NONE</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>The first four of these functions each set one of the counter fields in <i>pos</i> to the given value, and the other three to -1. This is useful to create a limit counter to stop <b>tickit_utf8_count</b>(3) or <b>tickit_utf8_countmore</b>(3) at the given position. The final function initialises all four fields to -1.</p>
<p>Each is also available as a macro which can be used to initialise a new <b>TickitStringPos</b> variable.</p>

<pre>  TickitStringPos limit = INIT_TICKIT_STRINGPOS_LIMIT_BYTES(b);
</pre> <h2>RETURN VALUE</h2>
<p>The functions all return no value. The macros expand to a struct initialiser expression.</p> <h2>SEE ALSO</h2>
<p><b>tickit_utf8_count</b>(3), <b>tickit_stringpos_zero</b>(3), <b>tickit</b>(7)</p>
