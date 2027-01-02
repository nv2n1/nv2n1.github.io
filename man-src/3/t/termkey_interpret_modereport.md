---
title: "termkey_interpret_modereport(3)"
name: "termkey_interpret_modereport"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_interpret_modereport/"
description: "termkey_interpret_modereport – interpret opaque mode report data"
---

<p>termkey_interpret_modereport – interpret opaque mode report data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_interpret_modereport(TermKey *tk, const TermKeyKey *key, 
    int *initial, int *mode, int *value);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_interpret_modereport</b>() fills in variables in the passed pointers according to the mode report event found in <i>key</i>. It should be called if <b>termkey_getkey</b>(3) or similar have returned a key event with the type of <b>TERMKEY_TYPE_MODEREPORT</b>.</p>
<p>Any pointer may instead be given as <b>NULL</b> to not return that value.</p>
<p>The <i>initial</i> variable will be filled with 0 for an ANSI mode report, or '?' for a DEC mode report. The <i>mode</i> variable will be filled with the number of the mode, and <i>value</i> will be filled with the value from the report.</p> <h2>RETURN VALUE</h2>
<p>If passed a <i>key</i> event of the type <b>TERMKEY_TYPE_MODEREPORT</b>, this function will return <b>TERMKEY_RES_KEY</b> and will affect the variables whose pointers were passed in, as described above.</p>
<p>For other event types it will return <b>TERMKEY_RES_NONE</b>, and its effects on any variables whose pointers were passed in, are undefined.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
