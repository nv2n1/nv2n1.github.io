---
title: "fido_dev_get_assert(3)"
name: "fido_dev_get_assert"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_get_assert/"
description: "fido_dev_get_assert – obtains an assertion from a FIDO2 device"
---

<p><code>fido_dev_get_assert</code> – obtains an assertion from a FIDO2 device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_get_assert(fido_dev_t *dev, fido_assert_t *assert, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_get_assert</code>() function asks the FIDO2 device represented by <var>dev</var> for an assertion according to the following parameters defined in <var>assert</var>:</p>

<ul> <li><code>relying party ID</code>;</li> <li><code>client data hash</code>;</li> <li><code>list of allowed credential IDs</code>;</li> <li><code>user presence and user verification attributes</code>.</li>
</ul>
<p>See fido_assert_set_authdata(3) for information on how these values are set.</p>
<p>If a PIN is not needed to authenticate the request against <var>dev</var>, then <var>pin</var> may be NULL. Otherwise <var>pin</var> must point to a NUL-terminated UTF-8 string.</p>
<p>After a successful call to <code>fido_dev_get_assert</code>(), the fido_assert_count(3), fido_assert_user_display_name(3), fido_assert_user_icon(3), fido_assert_user_name(3), fido_assert_authdata_ptr(3), fido_assert_user_id_ptr(3), fido_assert_sig_ptr(3), and fido_assert_sigcount(3) functions may be invoked on <var>assert</var> to retrieve the various attributes of the generated assertion.</p>
<p>Please note that <code>fido_dev_get_assert</code>() is synchronous and will block if necessary.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_get_assert</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_assert_new(3), fido_assert_set_authdata(3)</p>
