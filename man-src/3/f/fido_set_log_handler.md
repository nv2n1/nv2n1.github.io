---
title: "fido_set_log_handler(3)"
name: "fido_set_log_handler"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_set_log_handler/"
description: "fido_init, fido_set_log_handler – initialise the FIDO2 library"
---

<p><code>fido_init</code>, <code>fido_set_log_handler</code> – initialise the FIDO2 library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
typedef void fido_log_handler_t(const char *);
void
fido_init(int flags);
void
fido_set_log_handler(fido_log_handler_t *handler);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_init</code>() function initialises the <i>libfido2</i> library. Its invocation must precede that of any other <i>libfido2</i> function in the context of the executing thread.</p>
<p>If <code>FIDO_DEBUG</code> is set in <var>flags</var>, then debug output will be emitted by <i>libfido2</i> on <i>stderr</i>. Alternatively, the <code>FIDO_DEBUG</code> environment variable may be set.</p>
<p>If <code>FIDO_DISABLE_U2F_FALLBACK</code> is set in <var>flags</var>, then <i>libfido2</i> will not fallback to U2F in fido_dev_open(3) if a device claims to support FIDO2 but fails to respond to a CTAP 2.0 greeting.</p>
<p>The <code>fido_set_log_handler</code>() function causes <var>handler</var> to be called for each log line generated in the context of the executing thread. Lines passed to <var>handler</var> include a trailing newline character and are not printed by <i>libfido2</i> on <i>stderr</i>.</p> <h2>SEE ALSO</h2>
<p>fido_assert_new(3), fido_cred_new(3), fido_dev_info_manifest(3), fido_dev_open(3)</p>
