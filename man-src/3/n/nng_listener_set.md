---
title: "nng_listener_set(3)"
name: "nng_listener_set"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listener_set/"
description: "nng_listener_set – set listener option"
---

<p>nng_listener_set – set listener option</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listener_set(nng_listener l, const char *opt, const void *val,
    size_t valsz);
int nng_listener_set_bool(nng_listener l, const char *opt, bool bval);
int nng_listener_set_int(nng_listener l, const char *opt, int ival);
int nng_listener_set_ms(nng_listener l, const char *opt, nng_duration dur);
int nng_listener_set_ptr(nng_listener l, const char *opt, void *ptr);
int nng_listener_set_size(nng_listener l, const char *opt, size_t z);
int nng_listener_set_string(nng_listener l, const char *opt, const char *str);
int nng_listener_set_uint64(nng_listener l, const char *opt, uint64_t u64);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listener_set() functions are used to configure options for the listener <i>l</i>. The actual options that may be configured in this way vary, and many are documented in nng_options(5).</p>
<p>Additionally some transport-specific options are documented with the transports themselves.</p>

<p><br/>
<b>Note</b></p><p>Once a listener has started, it is generally not possible to change <br/> its configuration.</p>
 <h3>Forms</h3>
<p>In all of these forms, the option <i>opt</i> is configured on the listener <i>l</i>.</p>
<p>The details of the type, size, and semantics of the option will depend on the actual option, and will be documented with the option itself.</p>
<p>nng_listener_set()</p>
<p>This function is untyped, and can be used to configure any arbitrary data. The <i>val</i> pointer addresses the data to copy, and <i>valsz</i> is the size of the objected located at <i>val</i>.</p>

<p><br/>
<b>Note</b></p><p>This function is deprecated. Use one of the typed functions beelow instead.</p>
 <p>nng_listener_set_bool()</p>
<p>This function is for options which take a Boolean (bool). The <i>bval</i> is passed to the option.</p>
<p>nng_listener_set_int()</p>
<p>This function is for options which take an integer (int). The <i>ival</i> is passed to the option.</p>
<p>nng_listener_set_ms()</p>
<p>This function is used to configure time durations (such as timeouts) using type nng_duration. The duration <i>dur</i> is an integer number of milliseconds.</p>
<p>nng_listener_set_ptr()</p>
<p>This function is used to pass a pointer, <i>ptr</i>, to structured data. The data referenced by <i>ptr</i> is generally managed by other functions. For example, TLS configuration objects created with (nng_tls_config_alloc()) can be passed this way.</p>

<p><br/>
<b>Note</b></p><p>This form is somewhat special in that the object is generally <br/> not copied, but instead the <b>pointer</b> to the object is copied.</p>
 <p>nng_listener_set_size()</p>
<p>This function is used to configure a size, <i>z</i>, typically for buffer sizes, message maximum sizes, and similar options.</p>
<p>nng_listener_set_string()</p>
<p>This function is used to pass configure a string, <i>str</i>. Strings passed this way must be legal UTF-8 or ASCII strings, terminated with a NUL (\0) byte. (Other constraints may apply as well, see the documentation for each option for details.)</p>
<p>nng_listener_set_uint64()</p>
<p>This function is used to configure a 64-bit unsigned value, <i>u64</i>. This is typically used for options related to identifiers, network numbers, and similar.</p> <h2>RETURN VALUES</h2>
<p>These functions return 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_EBADTYPE</p>
<p>Incorrect type for option.</p>
<p>NNG_ECLOSED</p>
<p>Parameter <i>l</i> does not refer to an open listener.</p>
<p>NNG_EINVAL</p>
<p>The value being passed is invalid.</p>
<p>NNG_ENOTSUP</p>
<p>The option <i>opt</i> is not supported.</p>
<p>NNG_EREADONLY</p>
<p>The option <i>opt</i> is read-only.</p>
<p>NNG_ESTATE</p>
<p>The listener <i>l</i> is already started.</p> <h2>SEE ALSO</h2>
<p>nng_listen(3), nng_listener_create(3) nng_listener_get(3) nng_socket_set(3), nng_strerror(3), nng_duration(5), nng_listener(5), nng_options(5), nng(7)</p>
