---
title: "nvme_ctrl_get_keyring(2)"
name: "nvme_ctrl_get_keyring"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_keyring/"
description: "nvme_ctrl_get_keyring – Return keyring"
---

<p>nvme_ctrl_get_keyring – Return keyring</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ctrl_get_keyring (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller to be used for the lookup</dd>
</dl> <h2>RETURN</h2>
<p>Keyring or NULL if not set</p>
