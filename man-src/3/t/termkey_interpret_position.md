---
title: "termkey_interpret_position(3)"
name: "termkey_interpret_position"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_interpret_position/"
description: "termkey_interpret_position – interpret opaque cursor position event data"
---

<p>termkey_interpret_position – interpret opaque cursor position event data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_interpret_position(TermKey *tk, const TermKeyKey *key, 
    int *line, int *col);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_interpret_position</b>() fills in variables in the passed pointers according to the cursor position report event found in <i>key</i>. It should be called if <b>termkey_getkey</b>(3) or similar have returned a key event with the type of <b>TERMKEY_TYPE_POSITION</b>.</p>
<p>Any pointer may instead be given as <b>NULL</b> to not return that value.</p>
<p>The <i>line</i> and <i>col</i> variables will be filled in with the cursor position, indexed from 1. Note that due to the limited number of bytes in the <b>TermKeyKey</b> structure, the line and column numbers are limited to 2047 and 4095 respectively.</p> <h2>RETURN VALUE</h2>
<p>If passed a <i>key</i> event of the type <b>TERMKEY_TYPE_POSITION</b>, this function will return <b>TERMKEY_RES_KEY</b> and will affect the variables whose pointers were passed in, as described above.</p>
<p>For other event types it will return <b>TERMKEY_RES_NONE</b>, and its effects on any variables whose pointers were passed in, are undefined.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
