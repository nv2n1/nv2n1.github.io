---
title: "nng_pipe_getopt(3)"
name: "nng_pipe_getopt"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pipe_getopt/"
description: "nng_pipe_getopt – get pipe option"
---

<p>nng_pipe_getopt – get pipe option</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_pipe_getopt(nng_pipe p, const char *opt, void *val, size_t *valszp);
int nng_pipe_getopt_bool(nng_pipe p, const char *opt, bool *bvalp);
int nng_pipe_getopt_int(nng_pipe p, const char *opt, int *ivalp);
int nng_pipe_getopt_ms(nng_pipe p, const char *opt, nng_duration *durp);
int nng_pipe_getopt_ptr(nng_pipe p, const char *opt, void **ptr);
int nng_pipe_getopt_sockaddr(nng_pipe p, const char *opt, nng_sockaddr *sap);
int nng_pipe_getopt_string(nng_pipe p, const char *opt, char **strp);
int nng_pipe_getopt_size(nng_pipe p, const char *opt, size_t *zp);
int nng_pipe_getopt_uint64(nng_pipe p, const char *opt, uint64_t *u64p);</code></pre><h2>DESCRIPTION</h2>
<p><br/>
<b>Note</b></p><p>These functions are deprecated. Please see nng_pipe_get.</p>
 
<p>The nng_pipe_getopt() functions are used to retrieve option values for the pipe <i>p</i>. The actual options that may be retrieved in this way vary, and many are documented in nng_options(5). Additionally some transport-specific options and protocol-specific options are documented with the transports and protocols themselves.</p>

<p><br/>
<b>Note</b></p><p>All options on a pipe are read-only values. <br/> Modification of options may be done before the pipe is created using nng_listener_setopt() or nng_dialer_setopt().</p>
 <p>Any option that is set on a dialer or listener will normally be retrievable from pipes created by that dialer or listener.</p> <h3>Forms</h3>
<p>In all of these forms, the option <i>opt</i> is retrieved from the pipe <i>p</i>.</p>
<p>The details of the type, size, and semantics of the option will depend on the actual option, and will be documented with the option itself.</p>
<p>nng_pipe_getopt()</p>
<p>This is untyped, and can be used to retrieve the value of any option. A pointer to a buffer to receive the value in <i>val</i>, and the size of the buffer shall be stored at the location referenced by <i>valszp</i>.</p><p>When the function returns, the actual size of the data copied (or that would have been copied if sufficient space were present) is stored at the location referenced by <i>valszp</i>. If the caller’s buffer is not large enough to hold the entire object, then the copy is truncated. Therefore the caller should check for truncation by verifying that the size returned in <i>valszp</i> does not exceed the original buffer size.</p>
<p>It is acceptable to pass NULL for <i>val</i> if the value in <i>valszp</i> is zero. This can be used to determine the size of the buffer needed to receive the object.</p> 
<p><br/>
<b>Tip</b></p><p>It may be easier to use one of the typed forms of this function.</p>
 <p>nng_pipe_getopt_bool()</p>
<p>This function is for options which take a Boolean (bool). The value will be stored at <i>bvalp</i>.</p>
<p>nng_pipe_getopt_int()</p>
<p>This function is for options which take an integer (int). The value will be stored at <i>ivalp</i>.</p>
<p>nng_pipe_getopt_ms()</p>
<p>This function is used to retrieve time durations (nng_duration) in milliseconds, which are stored in <i>durp</i>.</p>
<p>nng_pipe_getopt_ptr()</p>
<p>This function is used to retrieve a pointer, <i>ptr</i>, to structured data. The data referenced by <i>ptr</i> is generally managed using other functions. Note that this form is somewhat special in that the object is generally not copied, but instead the <b>pointer</b> to the object is copied.</p>
<p>nng_pipe_getopt_size()</p>
<p>This function is used to retrieve a size into the pointer <i>zp</i>, typically for buffer sizes, message maximum sizes, and similar options.</p>
<p>nng_pipe_getopt_sockaddr()</p>
<p>This function is used to retrieve an nng_sockaddr into <i>sap</i>.</p>
<p>nng_pipe_getopt_string()</p>
<p>This function is used to retrieve a string into <i>strp</i>. This string is created from the source using nng_strdup() and consequently must be freed by the caller using nng_strfree() when it is no longer needed.</p>
<p>nng_pipe_getopt_uint64()</p>
<p>This function is used to retrieve a 64-bit unsigned value into the value referenced by <i>u64p</i>. This is typically used for options related to identifiers, network numbers, and similar.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EBADTYPE</p>
<p>Incorrect type for option.</p>
<p>NNG_ECLOSED</p>
<p>Parameter <i>p</i> does not refer to an open pipe.</p>
<p>NNG_ENOTSUP</p>
<p>The option <i>opt</i> is not supported.</p>
<p>NNG_ENOMEM</p>
<p>Insufficient memory exists.</p>
<p>NNG_EINVAL</p>
<p>Size of destination <i>val</i> too small for object.</p>
<p>NNG_EWRITEONLY</p>
<p>The option <i>opt</i> is write-only.</p> <h2>SEE ALSO</h2>
<p>nng_dialer_setopt(3) nng_getopt(3), nng_listener_setopt(3) nng_msg_get_pipe(3) nng_strdup(3), nng_strerror(3), nng_strfree(3), nng_duration(5), nng_options(5), nng_pipe(5), nng_sockaddr(5), nng(7)</p>
