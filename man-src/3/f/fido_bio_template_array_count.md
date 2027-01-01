---
title: "fido_bio_template_array_count(3)"
name: "fido_bio_template_array_count"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_bio_template_array_count/"
description: "fido_bio_template_array_count – FIDO2 biometric template API"
---

<p><code>fido_bio_template</code>, <code>fido_bio_template_array_count</code>, <code>fido_bio_template_array_free</code>, <code>fido_bio_template_array_new</code>, <code>fido_bio_template_free</code>, <code>fido_bio_template_id_len</code>, <code>fido_bio_template_id_ptr</code>, <code>fido_bio_template_name</code>, <code>fido_bio_template_new</code>, <code>fido_bio_template_set_id</code>, <code>fido_bio_template_set_name</code> – FIDO2 biometric template API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
#include &lt;fido/bio.h&gt;
fido_bio_template_t *
fido_bio_template_new(void);
void
fido_bio_template_free(fido_bio_template_t **template_p);
const char *
fido_bio_template_name(const fido_bio_template_t *template);
const unsigned char *
fido_bio_template_id_ptr(const fido_bio_template_t *template);
size_t
fido_bio_template_id_len(const fido_bio_template_t *template);
int
fido_bio_template_set_id(fido_bio_template_t *template, const unsigned char *ptr, size_t len);
int
fido_bio_template_set_name(fido_bio_template_t *template, const char *name);
fido_bio_template_array_t *
fido_bio_template_array_new(void);
void
fido_bio_template_array_free(fido_bio_template_array_t **array_p);
size_t
fido_bio_template_array_count(const fido_bio_template_array_t *array);
const fido_bio_template_t *
fido_bio_template(const fido_bio_template_array_t *array, size_t idx);</code></pre><h2>DESCRIPTION</h2>
<p>Existing FIDO2 biometric enrollments are abstracted in <i>libfido2</i> by the <var>fido_bio_template_t</var> and <var>fido_bio_template_array_t</var> types.</p>
<p>The functions described in this page allow a <var>fido_bio_template_t</var> type to be allocated, deallocated, changed, and inspected, and a <var>fido_bio_template_array_t</var> type to be allocated, deallocated, and inspected. For device operations on <var>fido_bio_template_t</var> and <var>fido_bio_template_array_t</var>, please refer to fido_bio_dev_get_info(3).</p>
<p>The <code>fido_bio_template_new</code>() function returns a pointer to a newly allocated, empty <var>fido_bio_template_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_bio_template_free</code>() function releases the memory backing <var>*template_p</var>, where <var>*template_p</var> must have been previously allocated by <code>fido_bio_template_new</code>(). On return, <var>*template_p</var> is set to NULL. Either <var>template_p</var> or <var>*template_p</var> may be NULL, in which case <code>fido_bio_template_free</code>() is a NOP.</p>
<p>The <code>fido_bio_template_name</code>() function returns a pointer to a NUL-terminated string containing the friendly name of <var>template</var>, or NULL if <var>template</var> does not have a friendly name set.</p>
<p>The <code>fido_bio_template_id_ptr</code>() function returns a pointer to the template id of <var>template</var>, or NULL if <var>template</var> does not have an id. The corresponding length can be obtained by <code>fido_bio_template_id_len</code>().</p>
<p>The <code>fido_bio_template_set_name</code>() function sets the friendly name of <var>template</var> to <var>name</var>. If <var>name</var> is NULL, the friendly name of <var>template</var> is unset.</p>
<p>The <code>fido_bio_template_array_new</code>() function returns a pointer to a newly allocated, empty <var>fido_bio_template_array_t</var> type. If memory cannot be allocated, NULL is returned.</p>
<p>The <code>fido_bio_template_array_free</code>() function releases the memory backing <var>*array_p</var>, where <var>*array_p</var> must have been previously allocated by <code>fido_bio_template_array_new</code>(). On return, <var>*array_p</var> is set to NULL. Either <var>array_p</var> or <var>*array_p</var> may be NULL, in which case <code>fido_bio_template_array_free</code>() is a NOP.</p>
<p>The <code>fido_bio_template_array_count</code>() function returns the number of templates in <var>array</var>.</p>
<p>The <code>fido_bio_template</code>() function returns a pointer to the template at index <var>idx</var> in <var>array</var>. Please note that the first template in <var>array</var> has an <var>idx</var> (index) value of 0.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_bio_template_set_id</code>() and <code>fido_bio_template_set_name</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_bio_dev_get_info(3), fido_bio_enroll_new(3)</p>
