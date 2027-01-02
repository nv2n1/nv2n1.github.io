---
title: "termkey_lookup_keyname(3)"
name: "termkey_lookup_keyname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_lookup_keyname/"
description: "termkey_lookup_keyname – look up a symbolic key value for a string name"
---

<p>termkey_lookup_keyname – look up a symbolic key value for a string name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
char *termkey_lookup_keyname(TermKey *tk, const char *keyname,
           TermKeySym *sym);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_lookup_keyname</b>() looks up the symbolic key value represented by the given string name. This is a case-sensitive comparison. The symbolic value is written to the variable addressed by <i>sym</i>. This function is a more general form of <b>termkey_keyname2sym</b>(3) because it can recognise a symbolic key name within a longer string, returning a pointer to the remainder of the input after the key name.</p>
<p>Because the key names are stored in an array indexed by the symbol number, this function has to perform a linear search of the names. Use of this function should be restricted to converting key names into symbolic values during a program's initialisation, so that efficient comparisons can be done while it is running.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_lookup_keyname</b>() returns a pointer to the first character after a recognised name, or <b>NULL</b> if the string does not begin with the name of a recognised symbolic key.</p> <h2>SEE ALSO</h2>
<p><b>termkey_get_keyname</b>(3), <b>termkey_keyname2sym</b>(3), <b>termkey_strpkey</b>(3), <b>termkey</b>(7)</p>
