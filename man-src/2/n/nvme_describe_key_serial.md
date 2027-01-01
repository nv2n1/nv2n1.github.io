---
title: "nvme_describe_key_serial(2)"
name: "nvme_describe_key_serial"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_describe_key_serial/"
description: "nvme_describe_key_serial – Return key description"
---

<p>nvme_describe_key_serial – Return key description</p> <h2>SYNOPSIS</h2>
<pre><code>char * nvme_describe_key_serial (long key_id );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>key_id</dt> 
<dd>Key serial number</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Fetches the description of the key or keyring identified by the serial number <i>key_id</i>.</p> <h2>RETURN</h2>
<p>The description of <i>key_id</i> or NULL on failure. The returned string needs to be freed by the caller.</p>
