---
title: "keyctl_restrict_keyring(3)"
name: "keyctl_restrict_keyring"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_restrict_keyring/"
description: "keyctl_restrict_keyring – restrict keys that may be linked to a keyring"
---

<p>keyctl_restrict_keyring – restrict keys that may be linked to a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_restrict_keyring(key_serial_t keyring,
const char *type, const char *restriction);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_restrict_keyring</b>() limits the linkage of keys to the given <i>keyring</i> using a provided key <i>type</i> and <i>restriction</i> scheme. The available options vary depending on the key type, and typically contain a restriction name possibly followed by key ids or other data relevant to the restriction. If the type and restriction are both <b>NULL,</b> the keyring will reject all links.</p> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_restrict_keyring</b>() returns <b>0</b>. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>A restriction cycle was avoided. Two keyrings cannot restrict each other.</dd> 
<dt><b>EEXIST</b></dt> 
<dd>The keyring is already restricted.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The restriction string is invalid or too large.</dd> 
<dt><b>ENOKEY</b></dt> 
<dd>The key type in the restriction is invalid or not available.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The provided key id references an item that is not a keyring.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The key type exists but does not support restrictions.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
