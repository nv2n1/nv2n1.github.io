---
title: "mifare_desfire_3k3des_key_new_with_version(3)"
name: "mifare_desfire_3k3des_key_new_with_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mifare_desfire_3k3des_key_new_with_version/"
description: "mifare_desfire_3k3des_key_new_with_version – Mifare DESFire keys Manipulation Functions"
---

<p><code>mifare_desfire_des_key_new</code>, <code>mifare_desfire_3des_key_new</code>, <code>mifare_desfire_3k3des_key_new</code>, <code>mifare_desfire_aes_key_new</code>, <code>mifare_desfire_des_key_new_with_version</code>, <code>mifare_desfire_3des_key_new_with_version</code>, <code>mifare_desfire_3k3des_key_new_with_version</code>, <code>mifare_desfire_aes_key_new _with_version,</code> <code>mifare_desfire_key_get_version</code>, <code>mifare_desfire_key_set_version</code>, <code>mifare_desfire_key_free</code> – Mifare DESFire keys Manipulation Functions</p> <h2>LIBRARY</h2>
<p>Mifare card manipulation library (libfreefare, -lfreefare)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;freefare.h&gt;
MifareDESFireKey
mifare_desfire_des_key_new(uint8_t value[8]);
MifareDESFireKey
mifare_desfire_3des_key_new(uint8_t value[16]);
MifareDESFireKey
mifare_desfire_3k3des_key_new(uint8_t value[24]);
MifareDESFireKey
mifare_desfire_aes_key_new(uint8_t value[16]);
MifareDESFireKey
mifare_desfire_des_key_new_with_version(uint8_t value[8]);
MifareDESFireKey
mifare_desfire_3des_key_new_with_version(uint8_t value[16]);
MifareDESFireKey
mifare_desfire_3k3des_key_new_with_version(uint8_t value[24]);
MifareDESFireKey
mifare_desfire_aes_key_new_with_version(uint8_t value[16], uint8_t version);
uint8_t
mifare_desfire_key_get_version(MifareDESFireKey key);
void
mifare_desfire_key_set_version(MifareDESFireKey key, uint8_t version);
void
mifare_desfire_key_free(MifareDESFireKey key);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>mifare_desfire_key_*</code>() family of functions allows management of Mifare DESFire keys.</p>
<p>The <code>mifare_desfire_des_key_new</code>(), <code>mifare_desfire_3des_key_new</code>(), <code>mifare_desfire_3k3des_key_new</code>() and <code>mifare_desfire_ades_key_new</code>() alocate a new key with the provided data <var>value</var>. The key version is set to <var>0</var>.</p>
<p>The <code>mifare_desfire_des_key_new_with_version</code>(), <code>mifare_desfire_3des_key_new_with_version</code>(), <code>mifare_desfire_3k3des_key_new_with_version</code>() and <code>mifare_desfire_aes_key_new_with_version</code>() functions are equivalent to the previous functions except that the key version is read from <var>value</var> (DES, 3DES, 3K3DES) or set to <var>version</var> (AES).</p>
<p>The version of a <var>MifareDESFireKey</var> can be extracted using <code>mifare_desfire_key_get_version</code>() and changed using <code>mifare_desfire_key_set_version.</code>()</p>
<p>The <code>mifare_desfire_key_free</code>() has to be called for each <var>MifareDESFireKey</var> after usage to reclaim memory.</p> <h2>RETURN VALUES</h2>
<p>Key allocations functions return the allocaed key of <var>NULL</var> on failure.</p> <h2>SEE ALSO</h2>
<p>mifare_desfire(3)</p> <h2>AUTHORS</h2>
<p>Romain Tartiere ⟨romain@il4p.org⟩</p>
