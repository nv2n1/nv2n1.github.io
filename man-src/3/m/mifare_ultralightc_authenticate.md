---
title: "mifare_ultralightc_authenticate(3)"
name: "mifare_ultralightc_authenticate"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_ultralightc_authenticate/"
description: "mifare_ultralight_connect, mifare_ultralight_disconnect, mifare_ultralight_read, mifare_ultralight_write – Mifare UltraLight Manipulation Functions"
---

<p><code>mifare_ultralight_connect</code>, <code>mifare_ultralight_disconnect</code>, <code>mifare_ultralight_read</code>, <code>mifare_ultralight_write</code>, – Mifare UltraLight Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
int
mifare_ultralight_connect(MifareTag tag);
int
mifare_ultralight_disconnect(MifareTag tag);
int
mifare_ultralight_read(MifareTag tag, const MifareUltralightPageNumber page, MifareUltralightPage *data);
int
mifare_ultralight_write(MifareTag tag, const MifareUltralightPageNumber page, const MifareUltralightPage data);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_ultralight_*</code>() functions allows management of Mifare UltraLight tags.</p>
<p>The <code>mifare_ultralight_connect</code>() function activates the specified <var>tag</var>.</p>
<p>A <var>page</var> of <var>data</var> can be read from a <var>tag</var> using <code>mifare_ultralight_read</code>(), and written using <code>mifare_ultralight_write</code>().</p>
<p>After usage, a <var>tag</var> is deactivated using <code>mifare_ultralight_disconnect</code>().</p> <h2>RETURN VALUES</h2>
<p>Unless stated otherwise, all functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p>freefare(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
