---
title: "fido_dev_set_pin_minlen_rpid(3)"
name: "fido_dev_set_pin_minlen_rpid"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_set_pin_minlen_rpid/"
description: "fido_dev_enable_entattest, fido_dev_toggle_always_uv, fido_dev_force_pin_change, fido_dev_set_pin_minlen, fido_dev_set_pin_minlen_rpid – CTAP 2.1 configuration authenticator API"
---

<p><code>fido_dev_enable_entattest</code>, <code>fido_dev_toggle_always_uv</code>, <code>fido_dev_force_pin_change</code>, <code>fido_dev_set_pin_minlen</code>, <code>fido_dev_set_pin_minlen_rpid</code> – CTAP 2.1 configuration authenticator API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/config.h&gt;
int
fido_dev_enable_entattest(fido_dev_t *dev, const char *pin);
int
fido_dev_toggle_always_uv(fido_dev_t *dev, const char *pin);
int
fido_dev_force_pin_change(fido_dev_t *dev, const char *pin);
int
fido_dev_set_pin_minlen(fido_dev_t *dev, size_t len, const char *pin);
int
fido_dev_set_pin_minlen_rpid(fido_dev_t *dev, const char * const *rpid, size_t n, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described in this page allow configuration of a CTAP 2.1 authenticator.</p>
<p>The <code>fido_dev_enable_entattest</code>() function enables the <i>Enterprise Attestation</i> feature on <var>dev</var>. <i>Enterprise Attestation</i> instructs the authenticator to include uniquely identifying information in subsequent attestation statements. The <var>pin</var> parameter may be NULL if <var>dev</var> does not have a PIN set.</p>
<p>The <code>fido_dev_toggle_always_uv</code>() function toggles the “user verification always” feature on <var>dev</var>. When set, this toggle enforces user verification at the authenticator level for all known credentials. If <var>dev</var> supports U2F (CTAP1) and the user verification methods supported by the authenticator do not allow protection of U2F credentials, the U2F subsystem will be disabled by the authenticator. The <var>pin</var> parameter may be NULL if <var>dev</var> does not have a PIN set.</p>
<p>The <code>fido_dev_force_pin_change</code>() function instructs <var>dev</var> to require a PIN change. Subsequent PIN authentication attempts against <var>dev</var> will fail until its PIN is changed.</p>
<p>The <code>fido_dev_set_pin_minlen</code>() function sets the minimum PIN length of <var>dev</var> to <var>len</var>. Minimum PIN lengths may only be increased.</p>
<p>The <code>fido_dev_set_pin_minlen_rpid</code>() function sets the list of relying party identifiers (RP IDs) that are allowed to obtain the minimum PIN length of <var>dev</var> through the CTAP 2.1 <code>FIDO_EXT_MINPINLEN</code> extension. The list of RP identifiers is denoted by <var>rpid</var>, a vector of <var>n</var> NUL-terminated UTF-8 strings. A copy of <var>rpid</var> is made, and no reference to it or its contents is kept. The maximum value of <var>n</var> supported by the authenticator can be obtained using fido_cbor_info_maxrpid_minpinlen(3).</p>
<p>Configuration settings are reflected in the payload returned by the authenticator in response to a fido_dev_get_cbor_info(3) call.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_enable_entattest</code>(), <code>fido_dev_toggle_always_uv</code>(), <code>fido_dev_force_pin_change</code>(), <code>fido_dev_set_pin_minlen</code>(), and <code>fido_dev_set_pin_minlen_rpid</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cbor_info_maxrpid_minpinlen(3), fido_cred_pin_minlen(3), fido_dev_get_cbor_info(3), fido_dev_reset(3)</p>
