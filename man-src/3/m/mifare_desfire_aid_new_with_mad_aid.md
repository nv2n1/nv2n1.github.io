---
title: "mifare_desfire_aid_new_with_mad_aid(3)"
name: "mifare_desfire_aid_new_with_mad_aid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_desfire_aid_new_with_mad_aid/"
description: "mifare_desfire_aid_new, mifare_desfire_aid_new_with_mad_aid, mifare_desfire_aid_get_aid – Mifare DESFire AID Manipulation Functions"
---

<p><code>mifare_desfire_aid_new</code>, <code>mifare_desfire_aid_new_with_mad_aid</code>, <code>mifare_desfire_aid_get_aid</code> – Mifare DESFire AID Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
MifareDESFireAID
mifare_desfire_aid_new(uint32_t aid);
MifareDESFireAID
mifare_desfire_aid_new_with_mad_aid(MadAid mad_aid, uint8_t n);
uint32_t
mifare_desfire_aid_get_aid(MifareDESFireAID aid);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_desfire_aid_*</code>() functions allows management of Mifare DESFire AIDs. The <code>mifare_desfire_aid_new</code>() function returns a new Mifare DESFire AID of value <var>aid</var>.</p>
<p>The <code>mifare_desfire_aid_new_with_mad_aid</code>() functions returns a new Mifare DESFire AID using a Mifare Classic AID <var>mad_aid</var> and <var>n</var> as the last nibble of the new AID.</p>
<p>Both <code>mifare_desfire_aid_new</code>() and <code>mifare_desfire_aid_new_with_mad_aid</code>() allocates memory that should be reclaimed using <a href="/docs/linux/man/3-free/">free</a>(3).</p>
<p>The <code>mifare_desfire_aid_get_aid</code>() function returns the <var>aid</var> of the provided Mifare DESFire AID.</p> <h2>RETURN VALUES</h2>
<p>The allocation functions returns the allocated AID on success, <var>NULL</var> otherwise.</p> <h2>SEE ALSO</h2>
<p>freefare(3), mifare_classic(3), <a href="/docs/linux/man/3-free/">free</a>(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@il4p.org⟩</p>
