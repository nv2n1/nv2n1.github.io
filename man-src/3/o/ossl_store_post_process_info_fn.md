---
title: "OSSL_STORE_post_process_info_fn(3)"
name: "ossl_store_post_process_info_fn"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_store_post_process_info_fn/"
description: "OSSL_STORE_CTX, OSSL_STORE_post_process_info_fn, OSSL_STORE_open, OSSL_STORE_open_ex, OSSL_STORE_ctrl, OSSL_STORE_load, OSSL_STORE_eof, OSSL_STORE_delete, OSSL_STORE_error, OSSL_STORE_close – Types and functions to read objects from a URI"
---

<p>OSSL_STORE_CTX, OSSL_STORE_post_process_info_fn, OSSL_STORE_open, OSSL_STORE_open_ex, OSSL_STORE_ctrl, OSSL_STORE_load, OSSL_STORE_eof, OSSL_STORE_delete, OSSL_STORE_error, OSSL_STORE_close – Types and functions to read objects from a URI</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/store.h&gt;
 typedef struct ossl_store_ctx_st OSSL_STORE_CTX;
 typedef OSSL_STORE_INFO *(*OSSL_STORE_post_process_info_fn)(OSSL_STORE_INFO *,
                                                             void *);
 OSSL_STORE_CTX *OSSL_STORE_open(const char *uri, const UI_METHOD *ui_method,
                                 void *ui_data,
                                 OSSL_STORE_post_process_info_fn post_process,
                                 void *post_process_data);
 OSSL_STORE_CTX *
 OSSL_STORE_open_ex(const char *uri, OSSL_LIB_CTX *libctx, const char *propq,
                    const UI_METHOD *ui_method, void *ui_data,
                    const OSSL_PARAM params[],
                    OSSL_STORE_post_process_info_fn post_process,
                    void *post_process_data);
 OSSL_STORE_INFO *OSSL_STORE_load(OSSL_STORE_CTX *ctx);
 int OSSL_STORE_eof(OSSL_STORE_CTX *ctx);
 int OSSL_STORE_delete(const char *uri, OSSL_LIB_CTX *libctx, const char *propq,
                       const UI_METHOD *ui_method, void *ui_data,
                       const OSSL_PARAM params[]);
 int OSSL_STORE_error(OSSL_STORE_CTX *ctx);
 int OSSL_STORE_close(OSSL_STORE_CTX *ctx);</code></pre><p>The following function has been deprecated since OpenSSL 3.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> int OSSL_STORE_ctrl(OSSL_STORE_CTX *ctx, int cmd, ... /* args */);</code></pre><h2>DESCRIPTION</h2>
<p>These functions help the application to fetch supported objects (see &quot;SUPPORTED OBJECTS&quot; in <b>OSSL_STORE_INFO</b>(3) for information on which those are) from a given URI. The general method to do so is to &quot;open&quot; the URI using <b>OSSL_STORE_open()</b>, read each available and supported object using <b>OSSL_STORE_load()</b> as long as <b>OSSL_STORE_eof()</b> hasn't been reached, and finish it off with <b>OSSL_STORE_close()</b>.</p>
<p>The retrieved information is stored in a <b>OSSL_STORE_INFO</b>, which is further described in <b>OSSL_STORE_INFO</b>(3).</p> <h3>Types</h3>
<p><b>OSSL_STORE_CTX</b> is a context variable that holds all the internal information for <b>OSSL_STORE_open()</b>, <b>OSSL_STORE_open_ex()</b>, <b>OSSL_STORE_load()</b>, <b>OSSL_STORE_eof()</b> and <b>OSSL_STORE_close()</b> to work together.</p> <h3>Functions</h3>
<p><b>OSSL_STORE_open_ex()</b> takes a uri or path <i>uri</i>, password UI method <i>ui_method</i> with associated data <i>ui_data</i>, and post processing callback <i>post_process</i> with associated data <i>post_process_data</i>, a library context <i>libctx</i> with an associated property query <i>propq</i>, and opens a channel to the data located at the URI and returns a <b>OSSL_STORE_CTX</b> with all necessary internal information. The given <i>ui_method</i> and <i>ui_data</i> will be reused by all functions that use <b>OSSL_STORE_CTX</b> when interaction is needed, for instance to provide a password. The auxiliary <b>OSSL_PARAM</b>(3) parameters in <i>params</i> can be set to further modify the store operation. The given <i>post_process</i> and <i>post_process_data</i> will be reused by <b>OSSL_STORE_load()</b> to manipulate or drop the value to be returned. The <i>post_process</i> function drops values by returning NULL, which will cause <b>OSSL_STORE_load()</b> to start its process over with loading the next object, until <i>post_process</i> returns something other than NULL, or the end of data is reached as indicated by <b>OSSL_STORE_eof()</b>.</p>
<p><b>OSSL_STORE_open()</b> is similar to <b>OSSL_STORE_open_ex()</b> but uses NULL for the <i>params</i>, the library context <i>libctx</i> and property query <i>propq</i>.</p>
<p><b>OSSL_STORE_ctrl()</b> takes a <b>OSSL_STORE_CTX</b>, and command number <i>cmd</i> and more arguments not specified here. The available loader specific command numbers and arguments they each take depends on the loader that's used and is documented together with that loader.</p>
<p>There are also global controls available:</p>
<dl> 
<dt><b>OSSL_STORE_C_USE_SECMEM</b></dt> 
<dd>Controls if the loader should attempt to use secure memory for any allocated <b>OSSL_STORE_INFO</b> and its contents. This control expects one argument, a pointer to an <i>int</i> that is expected to have the value 1 (yes) or 0 (no). Any other value is an error.</dd>
</dl>
<p><b>OSSL_STORE_load()</b> takes a <b>OSSL_STORE_CTX</b> and tries to load the next available object and return it wrapped with <b>OSSL_STORE_INFO</b>.</p>
<p><b>OSSL_STORE_delete()</b> deletes the object identified by <i>uri</i>.</p>
<p><b>OSSL_STORE_eof()</b> takes a <b>OSSL_STORE_CTX</b> and checks if we've reached the end of data.</p>
<p><b>OSSL_STORE_error()</b> takes a <b>OSSL_STORE_CTX</b> and checks if an error occurred in the last <b>OSSL_STORE_load()</b> call. Note that it may still be meaningful to try and load more objects, unless <b>OSSL_STORE_eof()</b> shows that the end of data has been reached.</p>
<p><b>OSSL_STORE_close()</b> takes a <b>OSSL_STORE_CTX</b>, closes the channel that was opened by <b>OSSL_STORE_open()</b> and frees all other information that was stored in the <b>OSSL_STORE_CTX</b>, as well as the <b>OSSL_STORE_CTX</b> itself. If <i>ctx</i> is NULL it does nothing.</p> <h2>NOTES</h2>
<p>A string without a scheme prefix (that is, a non-URI string) is implicitly interpreted as using the <i>file:</i> scheme.</p>
<p>There are some tools that can be used together with <b>OSSL_STORE_open()</b> to determine if any failure is caused by an unparsable URI, or if it's a different error (such as memory allocation failures); if the URI was parsable but the scheme unregistered, the top error will have the reason &quot;OSSL_STORE_R_UNREGISTERED_SCHEME&quot;.</p>
<p>These functions make no direct assumption regarding the pass phrase received from the password callback. The loaders may make assumptions, however. For example, the <b>file:</b> scheme loader inherits the assumptions made by OpenSSL functionality that handles the different file types; this is mostly relevant for PKCS#12 objects. See <b>passphrase-encoding</b>(7) for further information.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_STORE_open()</b> returns a pointer to a <b>OSSL_STORE_CTX</b> on success, or NULL on failure.</p>
<p><b>OSSL_STORE_load()</b> returns a pointer to a <b>OSSL_STORE_INFO</b> on success, or NULL on error or when end of data is reached. Use <b>OSSL_STORE_error()</b> and <b>OSSL_STORE_eof()</b> to determine the meaning of a returned NULL.</p>
<p><b>OSSL_STORE_eof()</b> returns 1 if the end of data has been reached or an error occurred, 0 otherwise.</p>
<p><b>OSSL_STORE_error()</b> returns 1 if an error occurred in an <b>OSSL_STORE_load()</b> call, otherwise 0.</p>
<p><b>OSSL_STORE_delete()</b>, <b>OSSL_STORE_ctrl()</b> and <b>OSSL_STORE_close()</b> return 1 on success, or 0 on failure.</p> <h2>SEE ALSO</h2>
<p><b>ossl_store</b>(7), <b>OSSL_STORE_INFO</b>(3), <b>OSSL_STORE_register_loader</b>(3), <b>passphrase-encoding</b>(7)</p> <h2>HISTORY</h2>
<p><b>OSSL_STORE_delete()</b> was added in OpenSSL 3.2.</p>
<p><b>OSSL_STORE_open_ex()</b> was added in OpenSSL 3.0.</p>
<p><b>OSSL_STORE_CTX</b>, <b>OSSL_STORE_post_process_info_fn()</b>, <b>OSSL_STORE_open()</b>, <b>OSSL_STORE_ctrl()</b>, <b>OSSL_STORE_load()</b>, <b>OSSL_STORE_eof()</b> and <b>OSSL_STORE_close()</b> were added in OpenSSL 1.1.1.</p>
<p>Handling of NULL <i>ctx</i> argument for <b>OSSL_STORE_close()</b> was introduced in OpenSSL 1.1.1h.</p>
<p><b>OSSL_STORE_ctrl()</b> and <b>OSSL_STORE_vctrl()</b> were deprecated in OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
