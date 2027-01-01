---
title: "fido_dev_make_cred(3)"
name: "fido_dev_make_cred"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_make_cred/"
description: "fido_dev_make_cred – generates a new credential on a FIDO2 device"
---

<p><code>fido_dev_make_cred</code> – generates a new credential on a FIDO2 device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_make_cred(fido_dev_t *dev, fido_cred_t *cred, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_make_cred</code>() function asks the FIDO2 device represented by <var>dev</var> to generate a new credential according to the following parameters defined in <var>cred</var>:</p>

<ul> <li><code>type</code>;</li> <li><code>client data hash</code>;</li> <li><code>relying party</code>;</li> <li><code>user attributes</code>;</li> <li><code>list of excluded credential IDs</code>;</li> <li><code>resident/discoverable key and user verification attributes</code>.</li>
</ul>
<p>See fido_cred_set_authdata(3) for information on how these values are set.</p>
<p>If a PIN is not needed to authenticate the request against <var>dev</var>, then <var>pin</var> may be NULL. Otherwise <var>pin</var> must point to a NUL-terminated UTF-8 string.</p>
<p>After a successful call to <code>fido_dev_make_cred</code>(), the fido_cred_authdata_ptr(3), fido_cred_pubkey_ptr(3), fido_cred_x5c_ptr(3), and fido_cred_sig_ptr(3) functions may be invoked on <var>cred</var> to retrieve the various parts of the generated credential.</p>
<p>Please note that <code>fido_dev_make_cred</code>() is synchronous and will block if necessary.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_make_cred</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cred_new(3), fido_cred_set_authdata(3)</p>
