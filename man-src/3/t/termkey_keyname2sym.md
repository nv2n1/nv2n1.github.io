---
title: "termkey_keyname2sym(3)"
name: "termkey_keyname2sym"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_keyname2sym/"
description: "termkey_keyname2sym – look up a symbolic key value for a string name"
---

<p>termkey_keyname2sym – look up a symbolic key value for a string name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeySym termkey_keyname2sym(TermKey *tk, const char *keyname);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_keyname2sym</b>() looks up the symbolic key value represented by the given string name. This is a case-sensitive comparison. If the given name is not found, <b>TERMKEY_SYM_UNKNOWN</b> is returned instead. This function is the inverse of <b>termkey_get_keyname</b>(3), and is a more specific form of <b>termkey_lookup_keyname</b>(3) which only recognises names as complete strings.</p>
<p>Because the key names are stored in an array indexed by the symbol number, this function has to perform a linear search of the names. Use of this function should be restricted to converting key names into symbolic values during a program's initialisation, so that efficient comparisons can be done while it is running.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_keyname2sym</b>() returns a symbolic key constant, or <b>TERMKEY_SYM_UNKNOWN</b>.</p> <h2>SEE ALSO</h2>
<p><b>termkey_get_keyname</b>(3), <b>termkey_lookup_keyname</b>(3), <b>termkey_strpkey</b>(3), <b>termkey</b>(7)</p>
