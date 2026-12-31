---
title: "tpm_loadkey(8)"
name: "tpm_loadkey"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_loadkey/"
description: "tpm_loadkey – load a key into persistent storage"
---

<p>tpm_loadkey – load a key into persistent storage</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_loadkey [-r HOST] [-hv] BLOB-FILE UUID-FILE</code></pre><h2>DESCRIPTION</h2>
<p>The program loads the key in BLOB-FILE into persistent storage and registers it using the UUID in UUID-FILE.</p>
<dl> 
<dt>-r HOST</dt> 
<dd>Perform operation on remote HOST.</dd> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_mkuuid/">tpm_mkuuid</a></b>(8), <b><a href="/docs/linux/man/8-tpm_mkaik/">tpm_mkaik</a></b>(8), <b><a href="/docs/linux/man/8-tpm_unloadkey/">tpm_unloadkey</a></b>(8)</p>
