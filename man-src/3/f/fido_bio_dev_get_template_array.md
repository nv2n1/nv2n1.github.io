---
title: "fido_bio_dev_get_template_array(3)"
name: "fido_bio_dev_get_template_array"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_bio_dev_get_template_array/"
description: "fido_bio_dev_get_template_array – FIDO2 biometric authenticator API"
---

<p><code>fido_bio_dev_get_info</code>, <code>fido_bio_dev_enroll_begin</code>, <code>fido_bio_dev_enroll_continue</code>, <code>fido_bio_dev_enroll_cancel</code>, <code>fido_bio_dev_enroll_remove</code>, <code>fido_bio_dev_get_template_array</code>, <code>fido_bio_dev_set_template_name</code> – FIDO2 biometric authenticator API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/bio.h&gt;
int
fido_bio_dev_get_info(fido_dev_t *dev, fido_bio_info_t *info);
int
fido_bio_dev_enroll_begin(fido_dev_t *dev, fido_bio_template_t *template, fido_bio_enroll_t *enroll, uint32_t timeout_ms, const char *pin);
int
fido_bio_dev_enroll_continue(fido_dev_t *dev, const fido_bio_template_t *template, fido_bio_enroll_t *enroll, uint32_t timeout_ms);
int
fido_bio_dev_enroll_cancel(fido_dev_t *dev);
int
fido_bio_dev_enroll_remove(fido_dev_t *dev, const fido_bio_template_t *template, const char *pin);
int
fido_bio_dev_get_template_array(fido_dev_t *dev, fido_bio_template_array_t *template_array, const char *pin);
int
fido_bio_dev_set_template_name(fido_dev_t *dev, const fido_bio_template_t *template, const char *pin);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described in this page allow biometric templates on a FIDO2 authenticator to be listed, created, removed, and customised. Please note that not all FIDO2 authenticators support biometric enrollment. For a description of the types involved, please refer to fido_bio_info_new(3), fido_bio_enroll_new(3), and fido_bio_template(3).</p>
<p>The <code>fido_bio_dev_get_info</code>() function populates <var>info</var> with sensor information from <var>dev</var>.</p>
<p>The <code>fido_bio_dev_enroll_begin</code>() function initiates a biometric enrollment on <var>dev</var>, instructing the authenticator to wait <var>timeout_ms</var> milliseconds. On success, <var>template</var> and <var>enroll</var> will be populated with the newly created template's information and enrollment status, respectively.</p>
<p>The <code>fido_bio_dev_enroll_continue</code>() function continues an ongoing enrollment on <var>dev</var>, instructing the authenticator to wait <var>timeout_ms</var> milliseconds. On success, <var>enroll</var> will be updated to reflect the status of the biometric enrollment.</p>
<p>The <code>fido_bio_dev_enroll_cancel</code>() function cancels an ongoing enrollment on <var>dev</var>.</p>
<p>The <code>fido_bio_dev_enroll_remove</code>() function removes <var>template</var> from <var>dev</var>.</p>
<p>The <code>fido_bio_dev_get_template_array</code>() function populates <var>template_array</var> with the templates currently enrolled on <var>dev</var>.</p>
<p>The <code>fido_bio_dev_set_template_name</code>() function sets the friendly name of <var>template</var> on <var>dev</var>.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_bio_dev_get_info</code>(), <code>fido_bio_dev_enroll_begin</code>(), <code>fido_bio_dev_enroll_continue</code>(), <code>fido_bio_dev_enroll_cancel</code>(), <code>fido_bio_dev_enroll_remove</code>(), <code>fido_bio_dev_get_template_array</code>(), and <code>fido_bio_dev_set_template_name</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_bio_enroll_new(3), fido_bio_info_new(3), fido_bio_template(3)</p>
