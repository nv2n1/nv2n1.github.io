---
title: "OSSL_trace_set_callback(3)"
name: "ossl_trace_set_callback"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_trace_set_callback/"
description: "OSSL_trace_set_channel, OSSL_trace_set_prefix, OSSL_trace_set_suffix, OSSL_trace_set_callback, OSSL_trace_cb – Enabling trace output"
---

<p>OSSL_trace_set_channel, OSSL_trace_set_prefix, OSSL_trace_set_suffix, OSSL_trace_set_callback, OSSL_trace_cb – Enabling trace output</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/trace.h&gt;
 typedef size_t (*OSSL_trace_cb)(const char *buf, size_t cnt,
                                 int category, int cmd, void *data);
 void OSSL_trace_set_channel(int category, BIO *bio);
 void OSSL_trace_set_prefix(int category, const char *prefix);
 void OSSL_trace_set_suffix(int category, const char *suffix);
 void OSSL_trace_set_callback(int category, OSSL_trace_cb cb, void  *data);</code></pre><h2>DESCRIPTION</h2>
<p>If available (see &quot;Configure Tracing&quot; below), the application can request internal trace output. This output comes in form of free text for humans to read.</p>
<p>The trace output is divided into categories which can be enabled individually. Every category can be enabled individually by attaching a so-called <i>trace channel</i> to it, which in the simplest case is just a BIO object to which the application can write the tracing output for this category. Alternatively, the application can provide a tracer callback in order to get more finegrained trace information. This callback will be wrapped internally by a dedicated BIO object.</p>
<p>For the tracing code, both trace channel types are indistinguishable. These are called a <i>simple trace channel</i> and a <i>callback trace channel</i>, respectively.</p>
<p><b>OSSL_TRACE_ENABLED</b>(3) can be used to check whether tracing is currently enabled for the given category. Functions like <b>OSSL_TRACE1</b>(3) and macros like <b>OSSL_TRACE_BEGIN</b>(3) can be used for producing free-text trace output.</p> <h3>Functions</h3>
<p><b>OSSL_trace_set_channel()</b> is used to enable the given trace &quot;category&quot; by attaching the <b>BIO</b> <i>bio</i> object as (simple) trace channel. On success the ownership of the BIO is transferred to the channel, so the caller must not free it directly.</p>
<p><b>OSSL_trace_set_prefix()</b> and <b>OSSL_trace_set_suffix()</b> can be used to add an extra line for each channel, to be output before and after group of tracing output. What constitutes an output group is decided by the code that produces the output. The lines given here are considered immutable; for more dynamic tracing prefixes, consider setting a callback with <b>OSSL_trace_set_callback()</b> instead.</p>
<p><b>OSSL_trace_set_callback()</b> is used to enable the given trace <i>category</i> by giving it the tracer callback <i>cb</i> with the associated data <i>data</i>, which will simply be passed through to <i>cb</i> whenever it's called. The callback function is internally wrapped by a dedicated BIO object, the so-called <i>callback trace channel</i>. This should be used when it's desirable to do form the trace output to something suitable for application needs where a prefix and suffix line aren't enough.</p>
<p><b>OSSL_trace_set_channel()</b> and <b>OSSL_trace_set_callback()</b> are mutually exclusive, calling one of them will clear whatever was set by the previous call.</p>
<p>Calling <b>OSSL_trace_set_channel()</b> with NULL for <i>channel</i> or <b>OSSL_trace_set_callback()</b> with NULL for <i>cb</i> disables tracing for the given <i>category</i>.</p> <h3>Trace callback</h3>
<p>The tracer callback must return a <b>size_t</b>, which must be zero on error and otherwise return the number of bytes that were output. It receives a text buffer <i>buf</i> with <i>cnt</i> bytes of text, as well as the <i>category</i>, a control number <i>cmd</i>, and the <i>data</i> that was passed to <b>OSSL_trace_set_callback()</b>.</p>
<p>The possible control numbers are:</p>
<dl> 
<dt><b>OSSL_TRACE_CTRL_BEGIN</b></dt> 
<dd>The callback is called from <b>OSSL_trace_begin()</b>, which gives the callback the possibility to output a dynamic starting line, or set a prefix that should be output at the beginning of each line, or something other.</dd> 
<dt><b>OSSL_TRACE_CTRL_WRITE</b></dt> 
<dd>This callback is called whenever data is written to the BIO by some regular BIO output routine. An arbitrary number of <b>OSSL_TRACE_CTRL_WRITE</b> callbacks can occur inside a group marked by a pair of <b>OSSL_TRACE_CTRL_BEGIN</b> and <b>OSSL_TRACE_CTRL_END</b> calls, but never outside such a group.</dd> 
<dt><b>OSSL_TRACE_CTRL_END</b></dt> 
<dd>The callback is called from <b>OSSL_trace_end()</b>, which gives the callback the possibility to output a dynamic ending line, or reset the line prefix that was set with <b>OSSL_TRACE_CTRL_BEGIN</b>, or something other.</dd>
</dl> <h3>Trace categories</h3>
<p>The trace categories are simple numbers available through macros.</p>
<dl> 
<dt><b>OSSL_TRACE_CATEGORY_TRACE</b></dt> 
<dd>Traces the OpenSSL trace API itself. <p>More precisely, this will generate trace output any time a new trace hook is set.</p> </dd> 
<dt><b>OSSL_TRACE_CATEGORY_INIT</b></dt> 
<dd>Traces OpenSSL library initialization and cleanup. <p>This needs special care, as OpenSSL will do automatic cleanup after exit from main(), and any tracing output done during this cleanup will be lost if the tracing channel or callback were cleaned away prematurely. A suggestion is to make such cleanup part of a function that's registered very early with <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3).</p> </dd> 
<dt><b>OSSL_TRACE_CATEGORY_TLS</b></dt> 
<dd>Traces the TLS/SSL protocol.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_TLS_CIPHER</b></dt> 
<dd>Traces the ciphers used by the TLS/SSL protocol.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_CONF</b></dt> 
<dd>Traces details about the provider configuration.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_PKCS5V2</b></dt> 
<dd>Traces PKCS#5 v2 key generation.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_PKCS12_KEYGEN</b></dt> 
<dd>Traces PKCS#12 key generation.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_PKCS12_DECRYPT</b></dt> 
<dd>Traces PKCS#12 decryption.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_X509V3_POLICY</b></dt> 
<dd>Traces X509v3 policy processing. <p>More precisely, this generates the complete policy tree at various point during evaluation.</p> </dd> 
<dt><b>OSSL_TRACE_CATEGORY_BN_CTX</b></dt> 
<dd>Traces BIGNUM context operations.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_CMP</b></dt> 
<dd>Traces CMP client and server activity.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_STORE</b></dt> 
<dd>Traces STORE operations.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_DECODER</b></dt> 
<dd>Traces decoder operations.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_ENCODER</b></dt> 
<dd>Traces encoder operations.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_REF_COUNT</b></dt> 
<dd>Traces decrementing certain ASN.1 structure references.</dd> 
<dt><b>OSSL_TRACE_CATEGORY_HTTP</b></dt> 
<dd>Traces the HTTP client, such as message headers being sent and received.</dd>
</dl>
<p>There is also <b>OSSL_TRACE_CATEGORY_ALL</b>, which works as a fallback and can be used to get <i>all</i> trace output.</p>
<p>Note, however, that in this case all trace output will effectively be associated with the 'ALL' category, which is undesirable if the application intends to include the category name in the trace output. In this case it is better to register separate channels for each trace category instead.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_trace_set_channel()</b>, <b>OSSL_trace_set_prefix()</b>, <b>OSSL_trace_set_suffix()</b>, and <b>OSSL_trace_set_callback()</b> return 1 on success, or 0 on failure.</p> <h2>EXAMPLES</h2>
<p>In all examples below, the trace producing code is assumed to be the following:</p>

<pre> int foo = 42;
 const char bar[] = { 0,  1,  2,  3,  4,  5,  6,  7,
                      8,  9, 10, 11, 12, 13, 14, 15 };
 OSSL_TRACE_BEGIN(TLS) {
     BIO_puts(trc_out, &quot;foo: &quot;);
     BIO_printf(trc_out, &quot;%d\n&quot;, foo);
     BIO_dump(trc_out, bar, sizeof(bar));
 } OSSL_TRACE_END(TLS);
</pre> <h3>Simple example</h3>
<p>An example with just a channel and constant prefix / suffix.</p>

<pre> int main(int argc, char *argv[])
 {
     BIO *err = BIO_new_fp(stderr, BIO_NOCLOSE | BIO_FP_TEXT);
     OSSL_trace_set_channel(OSSL_TRACE_CATEGORY_SSL, err);
     OSSL_trace_set_prefix(OSSL_TRACE_CATEGORY_SSL, &quot;BEGIN TRACE[TLS]&quot;);
     OSSL_trace_set_suffix(OSSL_TRACE_CATEGORY_SSL, &quot;END TRACE[TLS]&quot;);
     /* ... work ... */
 }
</pre>
<p>When the trace producing code above is performed, this will be output on standard error:</p>

<pre> BEGIN TRACE[TLS]
 foo: 42
 0000 - 00 01 02 03 04 05 06 07-08 09 0a 0b 0c 0d 0e 0f   ................
 END TRACE[TLS]
</pre> <h3>Advanced example</h3>
<p>This example uses the callback, and depends on pthreads functionality.</p>

<pre> static size_t cb(const char *buf, size_t cnt,
                 int category, int cmd, void *vdata)
 {
     BIO *bio = vdata;
     const char *label = NULL;
     switch (cmd) {
     case OSSL_TRACE_CTRL_BEGIN:
         label = &quot;BEGIN&quot;;
         break;
     case OSSL_TRACE_CTRL_END:
         label = &quot;END&quot;;
         break;
     }
     if (label != NULL) {
         union {
             pthread_t tid;
             unsigned long ltid;
         } tid;
         tid.tid = pthread_self();
         BIO_printf(bio, &quot;%s TRACE[%s]:%lx\n&quot;,
                    label, OSSL_trace_get_category_name(category), tid.ltid);
     }
     return (size_t)BIO_puts(bio, buf);
 }
 int main(int argc, char *argv[])
 {
     BIO *err = BIO_new_fp(stderr, BIO_NOCLOSE | BIO_FP_TEXT);
     OSSL_trace_set_callback(OSSL_TRACE_CATEGORY_SSL, cb, err);
     /* ... work ... */
 }
</pre>
<p>The output is almost the same as for the simple example above.</p>

<pre> BEGIN TRACE[TLS]:7f9eb0193b80
 foo: 42
 0000 - 00 01 02 03 04 05 06 07-08 09 0a 0b 0c 0d 0e 0f   ................
 END TRACE[TLS]:7f9eb0193b80
</pre> <h2>NOTES</h2> <h3>Configure Tracing</h3>
<p>By default, the OpenSSL library is built with tracing disabled. To use the tracing functionality documented here, it is therefore necessary to configure and build OpenSSL with the 'enable-trace' option.</p>
<p>When the library is built with tracing disabled, the macro <b>OPENSSL_NO_TRACE</b> is defined in <i>&lt;openssl/opensslconf.h&gt;</i> and all functions described here are inoperational, i.e. will do nothing.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_TRACE_ENABLED</b>(3), <b>OSSL_TRACE_BEGIN</b>(3), <b>OSSL_TRACE1</b>(3), <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3)</p> <h2>HISTORY</h2>
<p><b>OSSL_trace_set_channel()</b>, <b>OSSL_trace_set_prefix()</b>, <b>OSSL_trace_set_suffix()</b>, and <b>OSSL_trace_set_callback()</b> were all added in OpenSSL 3.0.</p>
<p>The <b>OSSL_TRACE_CATEGORY_ENGINE_TABLE</b> and <b>OSSL_TRACE_CATEGORY_ENGINE_REF_COUNT</b> tracing categories were removed in OpenSSL 4.0. For details please see <b>ossl-guide-migration</b>(7)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2023 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
