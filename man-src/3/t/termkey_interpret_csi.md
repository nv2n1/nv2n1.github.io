---
title: "termkey_interpret_csi(3)"
name: "termkey_interpret_csi"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_interpret_csi/"
description: "termkey_interpret_csi – interpret unrecognised CSI sequence"
---

<p>termkey_interpret_csi – interpret unrecognised CSI sequence</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_interpret_csi(TermKey *tk, const TermKeyKey *key, 
    long *args[], size_t *nargs, unsigned long *cmd);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_interpret_csi</b>() fills in variables in the passed pointers according to the unrecognised CSI sequence event found in <i>key</i>. It should be called if <b>termkey_getkey</b>(3) or similar have returned a key event with the type of <b>TERMKEY_TYPE_UNKNOWN_CSI</b>. Note that it is important to call this function as soon as possible after obtaining a <b>TERMKEY_TYPE_CSI</b> key event; specifically, before calling <b>termkey_getkey</b>() or <b>termkey_waitkey</b>() again, as a subsequent call will overwrite the buffer space currently containing this sequence.</p>
<p>The <i>args</i> array will be filled with the numerical arguments of the CSI sequence. The number of elements available in this array should be given as the initial value of the value pointed to by <i>nargs</i>, which will be adjusted to give the number of arguments actually found when the function returns. The <i>cmd</i> variable will contain the CSI command value. If a leading byte was found (such as '?') then it will be bitwise-ored with the command value, shifted up by 8 bits. If an intermediate byte was found (such as '$') then it will be bitwise-ored with the command value, shifted up by 16 bits.</p>
<pre>    *cmd = command | (initial &lt;&lt; 8) | (intermediate &lt;&lt; 16);</pre> <h2>RETURN VALUE</h2>
<p>If passed a <i>key</i> event of the type <b>TERMKEY_TYPE_UNKNOWN_CSI</b>, this function will return <b>TERMKEY_RES_KEY</b> and will affect the variables whose pointers were passed in, as described above.</p>
<p>For other event types it will return <b>TERMKEY_RES_NONE</b>, and its effects on any variables whose pointers were passed in, are undefined.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
