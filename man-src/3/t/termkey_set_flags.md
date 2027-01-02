---
title: "termkey_set_flags(3)"
name: "termkey_set_flags"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_set_flags/"
description: "termkey_set_flags, termkey_get_flags – control the operational flags"
---

<p>termkey_set_flags, termkey_get_flags – control the operational flags</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
void termkey_set_flags(TermKey *tk, int newflags);
int termkey_get_flags(TermKey *tk);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_set_flags</b>() changes the set of operation flags in the <b>termkey</b>(7) instance to those given by <i>newflags</i>.</p>
<p><b>termkey_get_flags</b>() returns the value set by the last call to <b>termkey_set_flags</b>(), or the value given to the constructor.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_set_flags</b>() returns no value. <b>termkey_get_flags</b>() returns the current operational flags.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey</b>(7)</p>
