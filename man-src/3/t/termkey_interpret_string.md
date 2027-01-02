---
title: "termkey_interpret_string(3)"
name: "termkey_interpret_string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_interpret_string/"
description: "termkey_interpret_string – fetch stored control string"
---

<p>termkey_interpret_string – fetch stored control string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_interpret_string(TermKey *tk, const TermKeyKey *key, 
    const char **strp);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_interpret_string</b>() fetches the string stored in the <b>TermKey</b> instance from the most recently received <b>TERMKEY_TYPE_DCS</b> or <b>TERMKEY_TYPE_OSC</b> event. Note that it is important to call this function as soon as possible after obtaining a one of these string key event; specifically, before calling <b>termkey_getkey</b>() or <b>termkey_waitkey</b>() again, as a subsequent call will overwrite the buffer space currently containing this string.</p>
<p>The string pointer whose address is given by <i>strp</i> will be set to point at the actual stored string in the instance. The caller is free to read this string (which will be correctly NUL-terminated), but should not modify it. It is not necessary to <b>free</b>() the pointer; the containing <b>TermKey</b> instance will do that.</p> <h2>RETURN VALUE</h2>
<p>If passed the most recent <i>key</i> event of the type <b>TERMKEY_TYPE_DCS</b> or <b>TERMKEY_TYPE_OSC</b>, this function will return <b>TERMKEY_RES_KEY</b> and will affect the variables whose pointers were passed in, as described above.</p>
<p>For other event types, or stale events, it will return <b>TERMKEY_RES_NONE</b>, and its effects on any variables whose pointers were passed in are undefined.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
