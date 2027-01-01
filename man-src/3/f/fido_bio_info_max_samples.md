---
title: "fido_bio_info_max_samples(3)"
name: "fido_bio_info_max_samples"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_bio_info_max_samples/"
description: "fido_bio_info_new, fido_bio_info_free, fido_bio_info_type, fido_bio_info_max_samples – FIDO2 biometric sensor information API"
---

<p><code>fido_bio_info_new</code>, <code>fido_bio_info_free</code>, <code>fido_bio_info_type</code>, <code>fido_bio_info_max_samples</code> – FIDO2 biometric sensor information API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/bio.h&gt;
fido_bio_info_t *
fido_bio_info_new(void);
void
fido_bio_info_free(fido_bio_info_t **info_p);
uint8_t
fido_bio_info_type(const fido_bio_info_t *info);
uint8_t
fido_bio_info_max_samples(const fido_bio_info_t *info);</code></pre><h2>DESCRIPTION</h2>
<p>Biometric sensor metadata is abstracted in <i>libfido2</i> by the <var>fido_bio_info_t</var> type.</p>
<p>The functions described in this page allow a <var>fido_bio_info_t</var> type to be allocated, deallocated, and inspected. For device operations on <var>fido_bio_info_t</var>, please refer to fido_bio_dev_get_info(3).</p>
<p>The <code>fido_bio_info_new</code>() function returns a pointer to a newly allocated, empty <var>fido_bio_info_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_bio_info_free</code>() function releases the memory backing <var>*info_p</var>, where <var>*info_p</var> must have been previously allocated by <code>fido_bio_info_new</code>(). On return, <var>*info_p</var> is set to NULL. Either <var>info_p</var> or <var>*info_p</var> may be NULL, in which case <code>fido_bio_info_free</code>() is a NOP.</p>
<p>The <code>fido_bio_info_type</code>() function returns the fingerprint sensor type, which is <code>1</code> for touch sensors, and <code>2</code> for swipe sensors.</p>
<p>The <code>fido_bio_info_max_samples</code>() function returns the maximum number of successful samples required for enrollment.</p> <h2>SEE ALSO</h2>
<p>fido_bio_dev_get_info(3), fido_bio_enroll_new(3), fido_bio_template(3)</p>
