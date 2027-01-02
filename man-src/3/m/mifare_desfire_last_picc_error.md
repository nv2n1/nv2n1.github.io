---
title: "mifare_desfire_last_picc_error(3)"
name: "mifare_desfire_last_picc_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_desfire_last_picc_error/"
description: "freefare_strerror, freefare_strerror_r, freefare_perror, mifare_desfire_last_picc_error – Error Reporting Functions."
---

<p><code>freefare_strerror</code>, <code>freefare_strerror_r</code>, <code>freefare_perror</code>, <code>mifare_desfire_last_picc_error</code> – Error Reporting Functions.</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
const char *
freefare_strerror(MifareTag tag);
int
freefare_strerror_r(MifareTag tag, char *buffer, size_t len);
void
freefare_strerror(MifareTag tag, char *string);
uint8_t
mifare_desfire_last_pcd_error(MifareTag tag);
uint8_t
mifare_desfire_last_picc_error(MifareTag tag);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>freefare_strerror</code>() functions returns the error string corresponding to the last PCD or PICC error encounred using <var>tag</var>.</p>
<p>The <code>freefare_strerror_r</code>() functions does the same as <code>freefare_strerror</code>() but the error message is copied into <var>buffer</var> for a maximum size of <var>len</var> chars.</p>
<p>The <code>freefare_strerror</code>() function displays the last PCD or PICC error encounred using <var>tag</var> to stderr.</p>
<p>The <code>mifare_desfire_last_pcd_error</code>() function returns the error code of the last function call from the library.</p>
<p>The <code>mifare_desfire_last_picc_error</code>() function returns the error code returned by the last command run on <var>tag</var>.</p> <h2>RETURN VALUES</h2>
<p><code>freefare_strerror</code>() returns the error message, <code>freefare_strerror_r</code>() returns 0 on success, -1 on failure; <code>mifare_desfire_last_pcd_error</code>() and <code>mifare_desfire_last_picc_error</code>() return an error code or 0 if no error occured or if <var>tag</var> is not a Mifare DESFire target.</p> <h2>SEE ALSO</h2>
<p>freefare(3),</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@il4p.org⟩</p>
