---
title: "fido_bio_enroll_remaining_samples(3)"
name: "fido_bio_enroll_remaining_samples"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_bio_enroll_remaining_samples/"
description: "fido_bio_enroll_new, fido_bio_enroll_free, fido_bio_enroll_last_status, fido_bio_enroll_remaining_samples – FIDO2 biometric enrollment API"
---

<p><code>fido_bio_enroll_new</code>, <code>fido_bio_enroll_free</code>, <code>fido_bio_enroll_last_status</code>, <code>fido_bio_enroll_remaining_samples</code> – FIDO2 biometric enrollment API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/bio.h&gt;
#define FIDO_BIO_ENROLL_FP_GOOD				0x00
#define FIDO_BIO_ENROLL_FP_TOO_HIGH			0x01
#define FIDO_BIO_ENROLL_FP_TOO_LOW			0x02
#define FIDO_BIO_ENROLL_FP_TOO_LEFT			0x03
#define FIDO_BIO_ENROLL_FP_TOO_RIGHT			0x04
#define FIDO_BIO_ENROLL_FP_TOO_FAST			0x05
#define FIDO_BIO_ENROLL_FP_TOO_SLOW			0x06
#define FIDO_BIO_ENROLL_FP_POOR_QUALITY			0x07
#define FIDO_BIO_ENROLL_FP_TOO_SKEWED			0x08
#define FIDO_BIO_ENROLL_FP_TOO_SHORT			0x09
#define FIDO_BIO_ENROLL_FP_MERGE_FAILURE		0x0a
#define FIDO_BIO_ENROLL_FP_EXISTS			0x0b
#define FIDO_BIO_ENROLL_FP_DATABASE_FULL		0x0c
#define FIDO_BIO_ENROLL_NO_USER_ACTIVITY		0x0d
#define FIDO_BIO_ENROLL_NO_USER_PRESENCE_TRANSITION	0x0e
fido_bio_enroll_t *
fido_bio_enroll_new(void);
void
fido_bio_enroll_free(fido_bio_enroll_t **enroll_p);
uint8_t
fido_bio_enroll_last_status(const fido_bio_enroll_t *enroll);
uint8_t
fido_bio_enroll_remaining_samples(const fido_bio_enroll_t *enroll);</code></pre><h2>DESCRIPTION</h2>
<p>Ongoing FIDO2 biometric enrollments are abstracted in <i>libfido2</i> by the <var>fido_bio_enroll_t</var> type.</p>
<p>The functions described in this page allow a <var>fido_bio_enroll_t</var> type to be allocated, deallocated, and inspected. For device operations on <var>fido_bio_enroll_t</var>, please refer to fido_bio_dev_get_info(3).</p>
<p>The <code>fido_bio_enroll_new</code>() function returns a pointer to a newly allocated, empty <var>fido_bio_enroll_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_bio_enroll_free</code>() function releases the memory backing <var>*enroll_p</var>, where <var>*enroll_p</var> must have been previously allocated by <code>fido_bio_enroll_new</code>(). On return, <var>*enroll_p</var> is set to NULL. Either <var>enroll_p</var> or <var>*enroll_p</var> may be NULL, in which case <code>fido_bio_enroll_free</code>() is a NOP.</p>
<p>The <code>fido_bio_enroll_last_status</code>() function returns the enrollment status of <var>enroll</var>.</p>
<p>The <code>fido_bio_enroll_remaining_samples</code>() function returns the number of samples left for <var>enroll</var> to complete.</p> <h2>SEE ALSO</h2>
<p>fido_bio_dev_get_info(3), fido_bio_template(3)</p>
