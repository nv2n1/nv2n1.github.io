---
title: "OSSL_TRACE_STRING_MAX(3)"
name: "ossl_trace_string_max"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_trace_string_max/"
description: "OSSL_trace_enabled, OSSL_trace_begin, OSSL_trace_end, OSSL_TRACE_BEGIN, OSSL_TRACE_END, OSSL_TRACE_CANCEL, OSSL_TRACE, OSSL_TRACE1, OSSL_TRACE2, OSSL_TRACE3, OSSL_TRACE4, OSSL_TRACE5, OSSL_TRACE6, OSSL_TRACE7, OSSL_TRACE8, OSSL_TRACE9, OSSL_TRACEV, OSSL_TRACE_STRING, OSSL_TRACE_STRING_MAX, OSSL_trace_string, OSSL_TRACE_ENABLED – OpenSSL Tracing API"
---

<p>OSSL_trace_enabled, OSSL_trace_begin, OSSL_trace_end, OSSL_TRACE_BEGIN, OSSL_TRACE_END, OSSL_TRACE_CANCEL, OSSL_TRACE, OSSL_TRACE1, OSSL_TRACE2, OSSL_TRACE3, OSSL_TRACE4, OSSL_TRACE5, OSSL_TRACE6, OSSL_TRACE7, OSSL_TRACE8, OSSL_TRACE9, OSSL_TRACEV, OSSL_TRACE_STRING, OSSL_TRACE_STRING_MAX, OSSL_trace_string, OSSL_TRACE_ENABLED - OpenSSL Tracing API</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/trace.h&gt;
 int OSSL_trace_enabled(int category);
 BIO *OSSL_trace_begin(int category);
 void OSSL_trace_end(int category, BIO *channel);
 /* trace group macros */
 OSSL_TRACE_BEGIN(category) {
     ...
     if (some_error) {
         /* Leave trace group prematurely in case of an error */
         OSSL_TRACE_CANCEL(category);
         goto err;
     }
     ...
 } OSSL_TRACE_END(category);
 /* one-shot trace macros */
 OSSL_TRACE(category, text)
 OSSL_TRACE1(category, format, arg1)
 OSSL_TRACE2(category, format, arg1, arg2)
 ...
 OSSL_TRACE9(category, format, arg1, ..., arg9)
 OSSL_TRACE_STRING(category, text, full, data, len)
 #define OSSL_TRACE_STRING_MAX 80
 int OSSL_trace_string(BIO *out, int text, int full,
                       const unsigned char *data, size_t size);
 /* check whether a trace category is enabled */
 if (OSSL_TRACE_ENABLED(category)) {
     ...
 }</code></pre><h2>DESCRIPTION</h2>
<p>The functions described here are mainly interesting for those who provide OpenSSL functionality, either in OpenSSL itself or in a provider or similar.</p>
<p>If the tracing facility is enabled (see &quot;Configure Tracing&quot; below), these functions are used to generate free text tracing output.</p>
<p>The tracing output is divided into types which are enabled individually by the application. The tracing types are described in detail in &quot;Trace types&quot; in <b>OSSL_trace_set_callback</b>(3). The fallback type <b>OSSL_TRACE_CATEGORY_ALL</b> should <i>not</i> be used with the functions described here.</p>
<p>Tracing for a specific category is enabled at run-time if a so-called <i>trace channel</i> is attached to it. A trace channel is simply a BIO object to which the application can write its trace output.</p>
<p>The application has two different ways of registering a trace channel, either by directly providing a BIO object using <b>OSSL_trace_set_channel</b>(3), or by providing a callback routine using <b>OSSL_trace_set_callback</b>(3). The latter is wrapped internally by a dedicated BIO object, so for the tracing code both channel types are effectively indistinguishable. We call them a <i>simple trace channel</i> and a <i>callback trace channel</i>, respectively.</p>
<p>To produce trace output, it is necessary to obtain a pointer to the trace channel (i.e., the BIO object) using <b>OSSL_trace_begin()</b>, write to it using arbitrary BIO output routines, and finally releases the channel using <b>OSSL_trace_end()</b>. The <b>OSSL_trace_begin()</b>/<b>OSSL_trace_end()</b> calls surrounding the trace output create a group, which acts as a critical section (guarded by a mutex) to ensure that the trace output of different threads does not get mixed up.</p>
<p>The tracing code normally does not call OSSL_trace_{begin,end}() directly, but rather uses a set of convenience macros, see the &quot;Macros&quot; section below.</p> <h3>Functions</h3>
<p><b>OSSL_trace_enabled()</b> can be used to check if tracing for the given <i>category</i> is enabled, i.e., if the tracing facility has been statically enabled (see &quot;Configure Tracing&quot; below) and a trace channel has been registered using <b>OSSL_trace_set_channel</b>(3) or <b>OSSL_trace_set_callback</b>(3).</p>
<p><b>OSSL_trace_begin()</b> is used to start a tracing section, and get the channel for the given <i>category</i> in form of a BIO. This BIO can only be used for output. The pointer returned is NULL if the category is invalid or not enabled.</p>
<p><b>OSSL_trace_end()</b> is used to end a tracing section.</p>
<p>Using <b>OSSL_trace_begin()</b> and <b>OSSL_trace_end()</b> to wrap tracing sections is <i>mandatory</i>. The result of trying to produce tracing output outside of such sections is undefined.</p>
<p><b>OSSL_trace_string()</b> outputs <i>data</i> of length <i>size</i> as a string on BIO <i>out</i>. If <i>text</i> is 0, the function masks any included control characters apart from newlines and makes sure for nonempty input that the output ends with a newline. Unless <i>full</i> is nonzero, the length is limited (with a suitable warning) to <b>OSSL_TRACE_STRING_MAX</b> characters, which currently is 80.</p> <h3>Macros</h3>
<p>There are a number of convenience macros defined, to make tracing easy and consistent.</p>
<p><b>OSSL_TRACE_BEGIN()</b> and <b>OSSL_TRACE_END()</b> reserve the <b>BIO</b> &quot;trc_out&quot; and are used as follows to wrap a trace section:</p>

<pre> OSSL_TRACE_BEGIN(TLS) {
     BIO_printf(trc_out, ... );
 } OSSL_TRACE_END(TLS);
</pre>
<p>This will normally expand to:</p>

<pre> do {
     BIO *trc_out = OSSL_trace_begin(OSSL_TRACE_CATEGORY_TLS);
     if (trc_out != NULL) {
         ...
         BIO_printf(trc_out, ...);
     }
     OSSL_trace_end(OSSL_TRACE_CATEGORY_TLS, trc_out);
 } while (0);
</pre>
<p><b>OSSL_TRACE_CANCEL()</b> must be used before returning from or jumping out of a trace section:</p>

<pre> OSSL_TRACE_BEGIN(TLS) {
     if (some_error) {
         OSSL_TRACE_CANCEL(TLS);
         goto err;
     }
     BIO_printf(trc_out, ... );
 } OSSL_TRACE_END(TLS);
</pre>
<p>This will normally expand to:</p>

<pre> do {
     BIO *trc_out = OSSL_trace_begin(OSSL_TRACE_CATEGORY_TLS);
     if (trc_out != NULL) {
         if (some_error) {
             OSSL_trace_end(OSSL_TRACE_CATEGORY_TLS, trc_out);
             goto err;
         }
         BIO_printf(trc_out, ... );
     }
     OSSL_trace_end(OSSL_TRACE_CATEGORY_TLS, trc_out);
 } while (0);
</pre>
<p><b>OSSL_TRACE()</b> and <b>OSSL_TRACE1()</b>, <b>OSSL_TRACE2()</b>, ... <b>OSSL_TRACE9()</b> are so-called one-shot macros:</p>
<p>The macro call &quot;OSSL_TRACE(category, text)&quot;, produces literal text trace output.</p>
<p>The macro call &quot;OSSL_TRACEn(category, format, arg1, ..., argn)&quot; produces printf-style trace output with n format field arguments (n=1,...,9). It expands to:</p>

<pre> OSSL_TRACE_BEGIN(category) {
     BIO_printf(trc_out, format, arg1, ..., argN);
 } OSSL_TRACE_END(category)
</pre>
<p>Internally, all one-shot macros are implemented using a generic <b>OSSL_TRACEV()</b> macro, since C90 does not support variadic macros. This helper macro has a rather weird synopsis and should not be used directly.</p>
<p>The macro call &quot;OSSL_TRACE_STRING(category, text, full, data, len)&quot; outputs <i>data</i> of length <i>size</i> as a string if tracing for the given <i>category</i> is enabled. It expands to:</p>

<pre> OSSL_TRACE_BEGIN(category) {
     OSSL_trace_string(trc_out, text, full, data, len);
 } OSSL_TRACE_END(category)
</pre>
<p>The <b>OSSL_TRACE_ENABLED()</b> macro can be used to conditionally execute some code only if a specific trace category is enabled. In some situations this is simpler than entering a trace section using <b>OSSL_TRACE_BEGIN()</b> and <b>OSSL_TRACE_END()</b>. For example, the code</p>

<pre> if (OSSL_TRACE_ENABLED(TLS)) {
     ...
 }
</pre>
<p>expands to</p>

<pre> if (OSSL_trace_enabled(OSSL_TRACE_CATEGORY_TLS) {
     ...
 }
</pre> <h2>NOTES</h2>
<p>It is not needed to guard trace output function calls like <i>OSSL_TRACE(category, ...)</i> by <i>OSSL_TRACE_ENABLED(category)</i>.</p>
<p>If producing the trace output requires carrying out auxiliary calculations, this auxiliary code should be placed inside a conditional block which is executed only if the trace category is enabled.</p>
<p>The most natural way to do this is to place the code inside the trace section itself because it already introduces such a conditional block.</p>

<pre> OSSL_TRACE_BEGIN(TLS) {
     int var = do_some_auxiliary_calculation();
     BIO_printf(trc_out, &quot;var = %d\n&quot;, var);
 } OSSL_TRACE_END(TLS);
</pre>
<p>In some cases it is more advantageous to use a simple conditional group instead of a trace section. This is the case if calculations and tracing happen in different locations of the code, or if the calculations are so time consuming that placing them inside a (critical) trace section would create too much contention.</p>

<pre> if (OSSL_TRACE_ENABLED(TLS)) {
     int var = do_some_auxiliary_calculation();
     OSSL_TRACE1(&quot;var = %d\n&quot;, var);
 }
</pre>
<p>Note however that premature optimization of tracing code is in general futile and it's better to keep the tracing code as simple as possible. Because most often the limiting factor for the application's speed is the time it takes to print the trace output, not to calculate it.</p> <h3>Configure Tracing</h3>
<p>By default, the OpenSSL library is built with tracing disabled. To use the tracing functionality documented here, it is therefore necessary to configure and build OpenSSL with the 'enable-trace' option.</p>
<p>When the library is built with tracing disabled:</p>
<ul> <li>The macro <b>OPENSSL_NO_TRACE</b> is defined in <i>&lt;openssl/opensslconf.h&gt;</i>.</li> <li>all functions are still present, but <b>OSSL_trace_enabled()</b> will always report the categories as disabled, and all other functions will do nothing.</li> <li>the convenience macros are defined to produce dead code. For example, take this example from &quot;Macros&quot; section above:  <pre> OSSL_TRACE_BEGIN(TLS) {
     if (condition) {
         OSSL_TRACE_CANCEL(TLS);
         goto err;
     }
     BIO_printf(trc_out, ... );
 } OSSL_TRACE_END(TLS);
    </pre> <p>When the tracing API isn't operational, that will expand to:</p>  <pre> do {
     BIO *trc_out = NULL;
     if (0) {
         if (condition) {
             ((void)0);
             goto err;
         }
         BIO_printf(trc_out, ... );
     }
 } while (0);
    </pre> </li>
</ul> <h2>RETURN VALUES</h2>
<p><b>OSSL_trace_enabled()</b> returns 1 if tracing for the given <i>type</i> is operational and enabled, otherwise 0.</p>
<p><b>OSSL_trace_begin()</b> returns a <b>BIO</b> pointer if the given <i>type</i> is enabled, otherwise NULL.</p>
<p><b>OSSL_trace_string()</b> returns the number of characters emitted, or -1 on error.</p> <h2>SEE ALSO</h2>
<p><b>OSSL_trace_set_channel</b>(3), <b>OSSL_trace_set_callback</b>(3)</p> <h2>HISTORY</h2>
<p>The OpenSSL Tracing functions were added in OpenSSL 3.0.</p>
<p><b>OSSL_TRACE_STRING()</b>, OSSL_TRACE_STRING_MAX, and OSSL_trace_string were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
