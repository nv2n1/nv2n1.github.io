---
title: "KEYCTL_RESTRICT_KEYRING(2)"
name: "keyctl_restrict_keyring"
section: "2"
letter: "k"
url: "/docs/linux/man/2-keyctl_restrict_keyring/"
description: "KEYCTL_RESTRICT_KEYRING – restrict keys that may be linked to a keyring"
---

<p>KEYCTL_RESTRICT_KEYRING – restrict keys that may be linked to a keyring</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/keyctl.h&gt;  /* Definition of KEY* constants */
#include &lt;sys/syscall.h&gt;   /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_keyctl, KEYCTL_RESTRICT_KEYRING, key_serial_t keyring,
             const char *_Nullable type, const char *restriction);</code></pre><h2>DESCRIPTION</h2>
<p>Apply a key-linking restriction to the keyring with the ID provided in <i>keyring</i>. The caller must have <i>setattr</i> permission on the key. If <i>type</i> is NULL, any attempt to add a key to the keyring is blocked; otherwise it contains a pointer to a string with a key type name and <i>restriction</i> contains a pointer to string that describes the type-specific restriction. As of Linux 4.12, only the type &quot;asymmetric&quot; has restrictions defined:</p>
<dl> 
<dt><b>builtin_trusted</b></dt> 
<dd>Allows only keys that are signed by a key linked to the built-in keyring (&quot;.builtin_trusted_keys&quot;).</dd> 
<dt><b>builtin_and_secondary_trusted</b></dt> 
<dd>Allows only keys that are signed by a key linked to the secondary keyring (&quot;.secondary_trusted_keys&quot;) or, by extension, a key in a built-in keyring, as the latter is linked to the former.</dd> 
<dt><b>key_or_keyring:</b><i>key</i></dt> 
<dd></dd> 
<dt><b>key_or_keyring:</b><i>key</i><b>:chain</b></dt> 
<dd>If <i>key</i> specifies the ID of a key of type &quot;asymmetric&quot;, then only keys that are signed by this key are allowed.</dd>
<dd>If <i>key</i> specifies the ID of a keyring, then only keys that are signed by a key linked to this keyring are allowed.</dd> 
 
<dd>If &quot;:chain&quot; is specified, keys that are signed by a keys linked to the destination keyring (that is, the keyring with the ID specified in the <i>keyring</i> argument) are also allowed.</dd></dl>
<p>Note that a restriction can be configured only once for the specified keyring; once a restriction is set, it can't be overridden.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EDEADLK</b></dt> 
<dd>The requested keyring restriction would result in a cycle.</dd> 
<dt><b>EEXIST</b></dt> 
<dd><i>keyring</i> already has a restriction set.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>The type provided in <i>type</i> argument doesn't support setting key linking restrictions.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd><i>type</i> was &quot;asymmetric&quot;, and the key specified in the restriction specification provided in <i>restriction</i> has type other than &quot;asymmetric&quot; or &quot;keyring&quot;.</dd>
</dl> <h2>VERSIONS</h2>
<p>A wrapper is provided in the <i>libkeyutils</i> library: <b>keyctl_restrict_keyring</b>(3).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.12.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b>keyctl_restrict_keyring</b>(3)</p>
