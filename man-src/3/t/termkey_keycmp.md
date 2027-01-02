---
title: "termkey_keycmp(3)"
name: "termkey_keycmp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_keycmp/"
description: "termkey_keycmp – compare two key events"
---

<p>termkey_keycmp – compare two key events</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
int termkey_keycmp(TermKey *tk, const TermKeyKey *key1,
             const TermKeyKey *key2);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_keycmp</b>() compares two key structures and applies a total ordering, returning a value that is negative, zero, or positive, to indicate if the given structures are increasing, identical, or decreasing. Before comparison, copies of both referenced structures are taken, and canonicalised according to the rules for <b>termkey_canonicalise</b>(3).</p>
<p>Two structures of differing type are ordered <b>TERMKEY_TYPE_UNICODE</b>, <b>TERMKEY_TYPE_KEYSYM</b>, <b>TERMKEY_TYPE_FUNCTION</b>, <b>TERMKEY_TYPE_MOUSE</b>. Unicode structures are ordered by codepoint, keysym structures are ordered by keysym number, function structures are ordered by function key number, and mouse structures are ordered opaquely by an unspecified but consistent ordering. Within these values, keys different in modifier bits are ordered by the modifiers.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_keycmp</b>() returns an integer greater than, equal to, or less than zero to indicate the relation between the two given key structures.</p> <h2>SEE ALSO</h2>
<p><b>termkey_strpkey</b>(3), <b>termkey_canonicalise</b>(3), <b>termkey</b>(7)</p>
