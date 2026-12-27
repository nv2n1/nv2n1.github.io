---
title: "brlapi__pause(3)"
name: "brlapi__pause"
section: "3"
letter: "b"
url: "/docs/linux/man/3-brlapi__pause/"
description: "brlapi_misc – Miscellaneous functions"
---

<p>brlapi_misc – Miscellaneous functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int BRLAPI_STDCALL brlapi_pause (int timeout_ms)
int BRLAPI_STDCALL brlapi__pause (brlapi_handle_t *handle, int timeout_ms)
int BRLAPI_STDCALL brlapi_sync (void)
int BRLAPI_STDCALL brlapi__sync (brlapi_handle_t *handle)</code></pre> <h2>Function Documentation</h2> <h3>int <b>BRLAPI_STDCALL</b> brlapi__pause (<b>brlapi_handle_t</b> * handle, int timeout_ms)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi__sync (<b>brlapi_handle_t</b> * handle)</h3>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_pause (int timeout_ms)</h3>
<p>Waits until an event is received from the BrlAPI server</p>
<p><b>Parameters</b></p>
<p><i>timeout_ms</i> specifies an optional timeout which can be zero for polling, or -1 for infinite wait</p>
<p><b>Returns</b></p>
<p>0 on timeout, -1 on error, or on interruption by a signal or a parameter change notification, in which case brlapi_errno will be BRLAPI_ERROR_LIBCERR and errno will be EINTR.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h3>int <b>BRLAPI_STDCALL</b> brlapi_sync (void )</h3>
<p>Synchronize against any pending exception, and returns it. This allows to synchronously catch exception raised by brlapi_write calls. This works by temporarily replacing the current exception handler by its own handler.</p>
<p><b>Returns</b></p>
<p>0 if no exception was pending, -1 if an exception was caught.</p>
<p>References <b>BRLAPI_STDCALL</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for BrlAPI from the source code.</p>
