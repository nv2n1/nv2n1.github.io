---
title: "termkey_set_canonflags(3)"
name: "termkey_set_canonflags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_set_canonflags/"
description: "termkey_set_canonflags, termkey_get_canonflags – control the canonicalisation flags"
---

<p>termkey_set_canonflags, termkey_get_canonflags – control the canonicalisation flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
void termkey_set_canonflags(TermKey *tk, int newflags);
int termkey_get_canonflags(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_set_canonflags</b>() changes the set of canonicalisation flags in the <b>termkey</b>(7) instance to those given by <i>newflags</i>. For detail on the available flags and their meaning, see the <b>termkey</b> manpage.</p>
<p><b>termkey_get_canonflags</b>() returns the value set by the last call to <b>termkey_set_canonflags</b>().</p> <h2>RETURN VALUE</h2>
<p><b>termkey_set_canonflags</b>() returns no value. <b>termkey_get_canonflags</b>() returns the current canonicalisation flags.</p> <h2>SEE ALSO</h2>
<p><b>termkey_canonicalise</b>(3), <b>termkey</b>(7)</p>
