---
title: "termkey_canonicalise(3)"
name: "termkey_canonicalise"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_canonicalise/"
description: "termkey_canonicalise – canonicalise a key event"
---

<p>termkey_canonicalise – canonicalise a key event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
void termkey_canonicalise(TermKey *tk, TermKeyKey *key);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_canonicalise</b>(3) modifies the key event structure given by <i>key</i> according to the canonicalisation flags set on the given <b>termkey</b> instance. This operation is performed implicitly by <b>termkey_getkey</b>(3), <b>termkey_waitkey</b>(3) and <b>termkey_strpkey</b>(3), and is also provided explicitly by this function.</p>
<p>See <b>termkey</b>(7) for a list of canonicalisation flags.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_canonicalise</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>termkey_set_canonflags</b>(3), <b>termkey_waitkey</b>(3), <b>termkey_strpkey</b>(3), <b>termkey</b>(7)</p>
