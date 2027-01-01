---
title: "nng_dialer_get(3)"
name: "nng_dialer_get"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_dialer_get/"
description: "nng_dialer_get – get dialer option"
---

<p>nng_dialer_get – get dialer option</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_dialer_get(nng_dialer d, const char *opt, void *val, size_t *valszp);
int nng_dialer_get_bool(nng_dialer d, const char *opt, bool *bvalp);
int nng_dialer_get_int(nng_dialer d, const char *opt, int *ivalp);
int nng_dialer_get_ms(nng_dialer d, const char *opt, nng_duration *durp);
int nng_dialer_get_ptr(nng_dialer d, const char *opt, void **ptr);
int nng_dialer_get_size(nng_dialer d, const char *opt, size_t *zp);
int nng_dialer_get_addr(nng_dialer d, const char *opt, nng_sockaddr *sap);
int nng_dialer_get_string(nng_dialer d, const char *opt, char **strp);
int nng_dialer_get_uint64(nng_dialer d, const char *opt, uint64_t *u64p);
int nng_dialer_get_url(nng_dialer d, const nng_url **url);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_dialer_get() functions are used to retrieve option values for the dialer <i>d</i>. The actual options that may be retrieved in this way vary, and many are documented in nng_options(5).</p>
<p>Additionally some transport-specific options are documented with the transports themselves.</p> <h3>Forms</h3>
<p>In all of these forms, the option <i>opt</i> is retrieved from the dialer <i>d</i>. The forms vary based on the type of the option they take.</p>
<p>The details of the type, size, and semantics of the option will depend on the actual option, and will be documented with the option itself.</p>
<p>nng_dialer_get()</p>
<p>This function is untyped and can be used to retrieve the value of any option. The caller must store a pointer to a buffer to receive the value in <i>val</i>, and the size of the buffer shall be stored at the location referenced by <i>valszp</i>.</p><p>When the function returns, the actual size of the data copied (or that would have been copied if sufficient space were present) is stored at the location referenced by <i>valszp</i>. If the caller’s buffer is not large enough to hold the entire object, then the copy is truncated. Therefore the caller should validate that the returned size in <i>valszp</i> does not exceed the original buffer size to check for truncation.</p>
<p>It is acceptable to pass NULL for <i>val</i> if the value in <i>valszp</i> is zero. This can be used to determine the size of the buffer needed to receive the object.</p> 
<p><br/>
<b>Note</b></p><p>This function is deprecated. Use one of the typed functions listed below instead.</p>
 <p>nng_dialer_get_bool()</p>
<p>This function is for options which take a Boolean (bool). The value will be stored at <i>bvalp</i>.</p>
<p>nng_dialer_get_int()</p>
<p>This function is for options which take an integer (int). The value will be stored at <i>ivalp</i>.</p>
<p>nng_dialer_get_ms()</p>
<p>This function is used to retrieve time durations (such as timeouts), stored in <i>durp</i> as a number of milliseconds. (The special value NNG_DURATION_INFINITE means an infinite amount of time, and the special value NNG_DURATION_DEFAULT means a context-specific default.)</p>
<p>nng_dialer_get_ptr()</p>
<p>This function is used to retrieve a pointer, <i>ptr</i>, to structured data. The data referenced by <i>ptr</i> is generally managed using other functions. Note that this form is somewhat special in that the object is generally not copied, but instead the <b>pointer</b> to the object is copied.</p>
<p>nng_dialer_get_size()</p>
<p>This function is used to retrieve a size into the pointer <i>zp</i>, typically for buffer sizes, message maximum sizes, and similar options.</p>
<p>nng_dialer_get_addr()</p>
<p>This function is used to retrieve an nng_sockaddr into the value referenced by <i>sap</i>.</p>
<p>nng_dialer_get_string()</p>
<p>This function is used to retrieve a string into <i>strp</i>. This string is created from the source using nng_strdup() and consequently must be freed by the caller using nng_strfree() when it is no longer needed.</p>
<p>nng_dialer_get_uint64()</p>
<p>This function is used to retrieve a 64-bit unsigned value into the value referenced by <i>u64p</i>. This is typically used for options related to identifiers, network numbers, and similar.</p>
<p>nng_dialer_get_url()</p>
<p>This function is used to obtain the URL that dialer is configured for.</p> <h2>RETURN VALUES</h2>
<p>These functions returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EBADTYPE</p>
<p>Incorrect type for option.</p>
<p>NNG_ECLOSED</p>
<p>Parameter <i>d</i> does not refer to an open dialer.</p>
<p>NNG_EINVAL</p>
<p>Size of destination <i>val</i> too small for object.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory exists.</p>
<p>NNG_ENOTSUP</p>
<p>The option <i>opt</i> is not supported.</p>
<p>NNG_EWRITEONLY</p>
<p>The option <i>opt</i> is write-only.</p> <h2>SEE ALSO</h2>
<p>nng_dialer_create(3) nng_dialer_set(3) nng_strdup(3), nng_strerror(3), nng_strfree(3), nng_dialer(5), nng_duration(5), nng_options(5), nng_sockaddr(5), nng(7)</p>
