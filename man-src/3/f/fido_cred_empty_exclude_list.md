---
title: "fido_cred_empty_exclude_list(3)"
name: "fido_cred_empty_exclude_list"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_cred_empty_exclude_list/"
description: "fido_cred_exclude, fido_cred_empty_exclude_list – manage exclude lists in a FIDO2 credential"
---

<p><code>fido_cred_exclude</code>, <code>fido_cred_empty_exclude_list</code> – manage exclude lists in a FIDO2 credential</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_cred_exclude(fido_cred_t *cred, const unsigned char *ptr, size_t len);
int
fido_cred_empty_exclude_list(fido_cred_t *cred);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_cred_exclude</code>() function adds <var>ptr</var> to the list of credentials excluded by <var>cred</var>, where <var>ptr</var> points to a credential ID of <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept. If <code>fido_cred_exclude</code>() fails, the existing list of excluded credentials is preserved.</p>
<p>If <code>fido_cred_exclude</code> returns success and <var>cred</var> is later passed to fido_dev_make_cred(3) on a device that contains the credential denoted by <var>ptr</var>, then fido_dev_make_cred(3) will fail.</p>
<p>For the format of a FIDO2 credential ID, please refer to the Web Authentication (webauthn) standard.</p>
<p>The <code>fido_cred_empty_exclude_list</code>() function empties the list of credentials excluded by <var>cred</var>.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_cred_exclude</code>() and <code>fido_cred_empty_exclude_list</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cred_new(3), fido_cred_set_authdata(3), fido_dev_make_cred(3)</p>
