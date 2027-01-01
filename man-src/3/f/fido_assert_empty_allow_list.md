---
title: "fido_assert_empty_allow_list(3)"
name: "fido_assert_empty_allow_list"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_assert_empty_allow_list/"
description: "fido_assert_allow_cred, fido_assert_empty_allow_list – manage allow lists in a FIDO2 assertion"
---

<p><code>fido_assert_allow_cred</code>, <code>fido_assert_empty_allow_list</code> – manage allow lists in a FIDO2 assertion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_assert_allow_cred(fido_assert_t *assert, const unsigned char *ptr, size_t len);
int
fido_assert_empty_allow_list(fido_assert_t *assert);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_assert_allow_cred</code>() function adds <var>ptr</var> to the list of credentials allowed in <var>assert</var>, where <var>ptr</var> points to a credential ID of <var>len</var> bytes. A copy of <var>ptr</var> is made, and no references to the passed pointer are kept. If <code>fido_assert_allow_cred</code>() fails, the existing list of allowed credentials is preserved.</p>
<p>For the format of a FIDO2 credential ID, please refer to the Web Authentication (webauthn) standard.</p>
<p>The <code>fido_assert_empty_allow_list</code>() function empties the list of credentials allowed in <var>assert</var>.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_assert_allow_cred</code>() and <code>fido_assert_empty_allow_list</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_assert_new(3), fido_assert_set_authdata(3), fido_dev_get_assert(3)</p>
