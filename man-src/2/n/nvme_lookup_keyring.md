---
title: "nvme_lookup_keyring(2)"
name: "nvme_lookup_keyring"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lookup_keyring/"
description: "nvme_lookup_keyring – Lookup keyring serial number"
---

<p>nvme_lookup_keyring – Lookup keyring serial number</p> <h2>SYNOPSIS</h2>
<pre><code>long nvme_lookup_keyring (const char *keyring );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring</dt> 
<dd>Keyring name</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Looks up the serial number of the keyring <i>keyring</i>.</p> <h2>RETURN</h2>
<p>The key serial number of the keyring or 0 with errno set otherwise.</p>
