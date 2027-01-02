---
title: "mifare_application_alloc(3)"
name: "mifare_application_alloc"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_application_alloc/"
description: "mifare_application_alloc, mifare_application_find, mifare_application_free, mifare_application_read, mifare_application_write – Mifare Applications Manipulation Functions"
---

<p><code>mifare_application_alloc</code>, <code>mifare_application_find</code>, <code>mifare_application_free</code>, <code>mifare_application_read</code>, <code>mifare_application_write</code> – Mifare Applications Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
MifareClassicSectorNumber *
mifare_application_alloc(Mad mad, MadAid aid, size_t size);
void
mifare_application_free(Mad mad, MadAid aid);
MifareClassicSectorNumber *
mifare_application_find(Mad mad, MadAid aid);
ssize_t
mifare_application_read(MifareTag tag, Mad mad, MadAid aid, void *buf, size_t nbytes, MifareClassicKey key, MifareClassicKeyType key_type);
ssize_t
mifare_application_write(MifareTag tag, Mad mad, MadAid aid, const void *buf, size_t nbytes, MifareClassicKey key, MifareClassicKeyType key_type);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_application_*</code>() functions facilitate management of applications in a Mifare Application Directory.</p>
<p>The <code>mifare_application_alloc</code>() function allocates enought sectors to store <var>size</var> bytes for the Application Identifier <var>aid</var> and returns the list of allocated sectors.</p>
<p>The list of the sectors previously allocated for <var>aid</var> in a <var>mad</var> can be requested using <code>mifare_application_find</code>().</p>
<p>An application can be removed from a <var>mad</var> using <code>mifare_application_free</code>().</p>
<p>The <code>mifare_application_read</code>() reads at most <var>nbytes</var> of the application identified by <var>aid</var> in the <var>mad</var> on the <var>tag</var> and copy them into <var>buf.</var> The function returns the amount of data it copied, or -1 on error.</p>
<p>The <code>mifare_application_write</code>() functions writes at most <var>nbytes</var> of <var>buf</var> in the application identified by <var>aid</var> on the <var>mad</var> of the <var>tag</var> and returns the quantity of data written, or -1 on error.</p> <h2>IMPLEMENTATION NOTES</h2>
<p>The <code>mifare_application_alloc</code>() function will try to avoid wasting space and might not allocate sectors sequentially if a large amount of space is requested and the target has sectors of different size.</p>
<p>The <var>nbytes</var> argument of <code>mifare_application_read</code>() and <code>mifare_application_write</code>() does not need to be aligned on blocks not sectors.</p> <h2>RETURN VALUES</h2>
<p>Unless stated otherwise, all functions return a value greater than or equal to <var>0</var> on success or <var>-1</var> on failure.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-mad/">mad</a>(3), mifare_classic(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@blogreen.org⟩ <br/> Romuald Conty ⟨romuald@libnfc.org⟩</p>
