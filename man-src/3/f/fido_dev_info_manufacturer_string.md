---
title: "fido_dev_info_manufacturer_string(3)"
name: "fido_dev_info_manufacturer_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_info_manufacturer_string/"
description: "fido_dev_info_manufacturer_string – FIDO2 device discovery functions"
---

<p><code>fido_dev_info_manifest</code>, <code>fido_dev_info_new</code>, <code>fido_dev_info_free</code>, <code>fido_dev_info_ptr</code>, <code>fido_dev_info_path</code>, <code>fido_dev_info_product</code>, <code>fido_dev_info_vendor</code>, <code>fido_dev_info_manufacturer_string</code>, <code>fido_dev_info_product_string</code>, <code>fido_dev_info_set</code> – FIDO2 device discovery functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_info_manifest(fido_dev_info_t *devlist, size_t ilen, size_t *olen);
fido_dev_info_t *
fido_dev_info_new(size_t n);
void
fido_dev_info_free(fido_dev_info_t **devlist_p, size_t n);
const fido_dev_info_t *
fido_dev_info_ptr(const fido_dev_info_t *devlist, size_t i);
const char *
fido_dev_info_path(const fido_dev_info_t *di);
int16_t
fido_dev_info_product(const fido_dev_info_t *di);
int16_t
fido_dev_info_vendor(const fido_dev_info_t *di);
const char *
fido_dev_info_manufacturer_string(const fido_dev_info_t *di);
const char *
fido_dev_info_product_string(const fido_dev_info_t *di);
int
fido_dev_info_set(fido_dev_info_t *devlist, size_t i, const char *path, const char *manufacturer, const char *product, const fido_dev_io_t *io, const fido_dev_transport_t *transport);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_info_manifest</code>() function fills <var>devlist</var> with up to <var>ilen</var> FIDO2 devices found by the underlying operating system. Currently only USB HID devices are supported. The number of discovered devices is returned in <var>olen</var>, where <var>olen</var> is an addressable pointer.</p>
<p>The <code>fido_dev_info_new</code>() function returns a pointer to a newly allocated, empty device list with <var>n</var> available slots. If memory is not available, NULL is returned.</p>
<p>The <code>fido_dev_info_free</code>() function releases the memory backing <var>*devlist_p</var>, where <var>*devlist_p</var> must have been previously allocated by <code>fido_dev_info_new</code>(). The number <var>n</var> of allocated slots must also be provided. On return, <var>*devlist_p</var> is set to NULL. Either <var>devlist_p</var> or <var>*devlist_p</var> may be NULL, in which case <code>fido_dev_info_free</code>() is a NOP.</p>
<p>The <code>fido_dev_info_ptr</code>() function returns a pointer to slot number <var>i</var> of <var>devlist</var>. It is the caller's responsibility to ensure that <var>i</var> is bounded. Please note that the first slot has index 0.</p>
<p>The <code>fido_dev_info_path</code>() function returns the filesystem path or subsystem-specific identification string of <var>di</var>.</p>
<p>The <code>fido_dev_info_product</code>() function returns the product ID of <var>di</var>.</p>
<p>The <code>fido_dev_info_vendor</code>() function returns the vendor ID of <var>di</var>.</p>
<p>The <code>fido_dev_info_manufacturer_string</code>() function returns the manufacturer string of <var>di</var>. If <var>di</var> does not have an associated manufacturer string, <code>fido_dev_info_manufacturer_string</code>() returns an empty string.</p>
<p>The <code>fido_dev_info_product_string</code>() function returns the product string of <var>di</var>. If <var>di</var> does not have an associated product string, <code>fido_dev_info_product_string</code>() returns an empty string.</p>
<p>An example of how to use the functions described in this document can be found in the examples/manifest.c file shipped with <i>libfido2</i>.</p>
<p>The <code>fido_dev_info_set</code>() function initializes an entry in a device list allocated by <code>fido_dev_info_new</code>() with the specified path, manufacturer, and product strings, and with the specified I/O handlers and, optionally, transport functions, as described in fido_dev_set_io_functions(3). The <var>io</var> argument must be specified; the <var>transport</var> argument may be <code>NULL</code>. The path, I/O handlers, and transport functions will be used automatically by fido_dev_new_with_info(3) and fido_dev_open_with_info(3). An application can use this, for example, to substitute mock FIDO2 devices in testing for the real ones that <code>fido_dev_info_manifest</code>() would discover.</p> <h2>RETURN VALUES</h2>
<p>The <code>fido_dev_info_manifest</code>() function always returns <code>FIDO_OK</code>. If a discovery error occurs, the <var>olen</var> pointer is set to 0.</p>
<p>On success, the <code>fido_dev_info_set</code>() function returns <code>FIDO_OK</code>. On error, a different error code defined in <code>&lt;fido/err.h&gt;</code> is returned.</p>
<p>The pointers returned by <code>fido_dev_info_ptr</code>(), <code>fido_dev_info_path</code>(), <code>fido_dev_info_manufacturer_string</code>(), and <code>fido_dev_info_product_string</code>() are guaranteed to exist until <code>fido_dev_info_free</code>() is called on the corresponding device list.</p>
