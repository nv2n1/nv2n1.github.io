---
title: "tpm_unloadkey(8)"
name: "tpm_unloadkey"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tpm_unloadkey/"
description: "tpm_unloadkey – unload a key from persistent storage"
---

<p>tpm_unloadkey – unload a key from persistent storage</p> <h2>SYNOPSIS</h2>
<pre><code>tpm_loadkey [-r HOST] [-hv] UUID-FILE</code></pre><h2>DESCRIPTION</h2>
<p>The program unregisters the key associated with the UUID in UUID-FILE.</p>
<dl> 
<dt>-r HOST</dt> 
<dd>Perform operation on remote HOST.</dd> 
<dt>-h</dt> 
<dd>Display command usage info.</dd> 
<dt>-v</dt> 
<dd>Display command version info.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tpm_quote_tools/">tpm_quote_tools</a></b>(8), <b><a href="/docs/linux/man/8-tpm_loadkey/">tpm_loadkey</a></b>(8)</p>
