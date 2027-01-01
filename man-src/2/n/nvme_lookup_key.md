---
title: "nvme_lookup_key(2)"
name: "nvme_lookup_key"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lookup_key/"
description: "nvme_lookup_key – Lookup key serial number"
---

<p>nvme_lookup_key – Lookup key serial number</p> <h2>SYNOPSIS</h2>
<pre><code>long nvme_lookup_key (const char *type , const char *identity );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>type</dt> 
<dd>Key type</dd> 
<dt>identity</dt> 
<dd>Key description</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Looks up the serial number of the key <i>identity</i> with type type in the current session keyring.</p> <h2>RETURN</h2>
<p>The key serial number of the key or 0 with errno set otherwise.</p>
