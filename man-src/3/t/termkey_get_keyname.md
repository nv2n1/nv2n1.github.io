---
title: "termkey_get_keyname(3)"
name: "termkey_get_keyname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_get_keyname/"
description: "termkey_get_keyname – return a string name for a symbolic key"
---

<p>termkey_get_keyname – return a string name for a symbolic key</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
const char *termkey_get_keyname(TermKey *tk, TermKeySym sym);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_get_keyname</b>() returns a human-readable string name for the symbolic key value given by <i>sym</i>. The returned string is owned by the <b>termkey</b>(7) instance <i>tk</i> so should not be modified or freed. The returned pointer is guaranteed to be valid until the instance is released using <b>termkey_destroy</b>(3). This function is the inverse of <b>termkey_keyname2sym</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>termkey_get_key</b>() returns a pointer to a string.</p> <h2>SEE ALSO</h2>
<p><b>termkey_lookup_keyname</b>(3), <b>termkey_keyname2sym</b>(3), <b>termkey_strfkey</b>(3), <b>termkey</b>(7)</p>
