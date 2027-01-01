---
title: "keyctl_capabilities(3)"
name: "keyctl_capabilities"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl_capabilities/"
description: "keyctl_capabilities – Query subsystem capabilities"
---

<p>keyctl_capabilities – Query subsystem capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;keyutils.h&gt;
long keyctl_capabilities(unsigned char *buffer, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p><b>keyctl_capabilities</b>() queries the keyrings subsystem in the kernel to ask about its capabilities and fills in the array in the buffer with bits that indicate the presence or absence of specific features in the keyrings subsystem.</p>
<p>The function returns the amount of data the kernel has available, irrespective of the amount of buffer space available. If the buffer is shorter than the data, a short copy will be made; if the buffer is larger than the data, the excess space will be cleared.</p>
<p>If this operation is not available in the kernel, the keyutils library will emulate it as best it can and the capability bit that indicates if the kernel operation is available will be cleared.</p>
<p>In <i>buffer[0]</i>, the following capabilities exist:</p>
<dl> 
<dt><b>KEYCTL_CAPS0_CAPABILITIES</b></dt> 
<dd>This is set if the kernel supports this operation and cleared otherwise. If it is cleared, the rest of the flags are emulated.</dd> 
<dt><b>KEYCTL_CAPS0_PERSISTENT_KEYRINGS</b></dt> 
<dd>This is set if the kernel supports persistent keyrings and cleared otherwise. See <b>keyctl_get_persistent</b>(<b>3</b>).</dd> 
<dt><b>KEYCTL_CAPS0_DIFFIE_HELLMAN</b></dt> 
<dd>This is set if the kernel supports Diffie-Hellman calculation and cleared otherwise. See <b>keyctl_dh_compute</b>(<b>3</b>).</dd> 
<dt><b>KEYCTL_CAPS0_PUBLIC_KEY</b></dt> 
<dd>This is set if the kernel supports public-key operations and cleared otherwise. See <b>keyctl_pkey_query</b>(<b>3</b>).</dd> 
<dt><b>KEYCTL_CAPS0_BIG_KEY</b></dt> 
<dd>This is set if the kernel supports the big_key key type and cleared otherwise.</dd> 
<dt><b>KEYCTL_CAPS0_INVALIDATE</b></dt> 
<dd>This is set if the kernel supports key invalidation and cleared otherwise. See <b>keyctl_invalidate</b>(<b>3</b>).</dd> 
<dt><b>KEYCTL_CAPS0_RESTRICT_KEYRING</b></dt> 
<dd>This is set if the kernel supports restrictions on keyrings and cleared otherwise. See <b>keyctl_restrict_keyring</b>(<b>3</b>).</dd> 
<dt><b>KEYCTL_CAPS0_MOVE</b></dt> 
<dd>This is set if the kernel supports the move key operation and cleared otherwise. See <b>keyctl_move</b>(<b>3</b>).</dd>
</dl>
<p>In <i>buffer[1]</i>, the following capabilities exist:</p>
<dl> 
<dt><b>KEYCTL_CAPS1_NS_KEYRING_NAME</b></dt> 
<dd>This is set if the keyring names are segregated according to the user-namespace in which a keyring is created.</dd> 
<dt><b>KEYCTL_CAPS1_NS_KEY_TAG</b></dt> 
<dd>This is set if a key or keyring may get tagged with a namespace, thereby allowing multiple keys with the same type and description, but different namespace tags, to coexist within the same keyring. Tagging may be automatic depending on the key type. Only network-namespace tagging is currently used.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success <b>keyctl_capabilities</b>() returns the size of the data it has available, irrespective of the size of the buffer. On error, the value <b>-1</b> will be returned and <i>errno</i> will have been set to an appropriate error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The buffer cannot be written to.</dd>
</dl> <h2>LINKING</h2>
<p>This is a library function that can be found in <i>libkeyutils</i>. When linking, <b>-lkeyutils</b> should be specified to the linker.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/3-keyctl/">keyctl</a></b>(3), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
