---
title: "nvme_set_keyring(2)"
name: "nvme_set_keyring"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_keyring/"
description: "nvme_set_keyring – Link keyring for lookup"
---

<p>nvme_set_keyring – Link keyring for lookup</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_set_keyring (long keyring_id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>keyring_id</dt> 
<dd>Keyring id</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Links <i>keyring_id</i> into the session keyring such that its keys are available for further key lookups.</p> <h2>RETURN</h2>
<p>0 on success, a negative number on error with errno set.</p>
