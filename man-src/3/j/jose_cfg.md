---
title: "jose_cfg(3)"
name: "jose_cfg"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_cfg/"
description: "jose_cfg – José Configuration."
---

<p>jose_cfg – José Configuration.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef jose_cfg_t jose_cfg_auto_t
Defines a jose_cfg_t which calls jose_cfg_decref() at end of scope.</code></pre><h3>Functions</h3><p>jose_cfg_t * jose_cfg (void) Creates a new configuration instance. jose_cfg_t * jose_cfg_incref (jose_cfg_t *cfg) Increases the reference count of a configuration instance. void jose_cfg_decref (jose_cfg_t *cfg) Decreases the reference count of a configuration instance. void jose_cfg_set_err_func (jose_cfg_t *cfg, jose_cfg_err_t *err, void *misc) Sets the error handler function for this configuration instance. void * jose_cfg_get_err_misc (jose_cfg_t *cfg) Gets the miscellaneous data associated with the current error handler. void jose_cfg_err (jose_cfg_t *cfg, uint64_t err, const char *fmt,...) Submit an error.</p><h2>Detailed Description</h2>
<p>José Configuration.</p>

 <h2>Typedef Documentation</h2> <h3>typedef jose_cfg_t <b>jose_cfg_auto_t</b></h3>
<p>Defines a jose_cfg_t which calls <b>jose_cfg_decref()</b> at end of scope. For example:</p>

<pre>void foo() {
    jose_cfg_auto_t *cfg = jose_cfg();
    // jose_cfg_decref() implicitly called
}</pre> <h2>Function Documentation</h2> <h3>jose_cfg_t* jose_cfg (void)</h3>
<p>Creates a new configuration instance.</p>
<p><b>Returns:</b></p>
<p>A newly-allocated configuration instance.</p> <h3>jose_cfg_t* jose_cfg_incref (jose_cfg_t * cfg)</h3>
<p>Increases the reference count of a configuration instance. This function always succeeds.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context.</p>
<p><b>Returns:</b></p>
<p>The value of cfg<b> (for convenience).</b></p> <h3>void jose_cfg_decref (jose_cfg_t * cfg)</h3>
<p>Decreases the reference count of a configuration instance. When the reference count reaches zero, the configuration instance is freed.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context.</p> <h3>void jose_cfg_set_err_func (jose_cfg_t * cfg, jose_cfg_err_t * err, void * misc)</h3>
<p>Sets the error handler function for this configuration instance. The value of misc<i> will be passed to the error handler function.</i></p>
<p>You may pass NULL to err<i> to return to the default error handler.</i></p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context.
<br/>
<i>err</i> The error handler function you wish to enable.
<br/>
<i>misc</i> The miscellaneous data you wish to pass to the error handler.</p> <h3>void* jose_cfg_get_err_misc (jose_cfg_t * cfg)</h3>
<p>Gets the miscellaneous data associated with the current error handler.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context.</p>
<p><b>Returns:</b></p>
<p>The miscellaneous data associated with the error handler.</p> <h3>void jose_cfg_err (jose_cfg_t * cfg, uint64_t err, const char * fmt, ...)</h3>
<p>Submit an error. The error handler will be called with the error provided.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>err</i> The number corresponding to this error type.
<br/>
<i>fmt</i> A printf()-style format string.
<br/>
<i>...</i> The printf()-style arguments.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
