---
title: "wl_shm_buffer(3)"
name: "wl_shm_buffer"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_shm_buffer/"
description: "wl_shm_buffer – A SHM buffer."
---

<p>wl_shm_buffer – A SHM buffer.</p>
 <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>void * wl_shm_buffer_get_data (struct wl_shm_buffer *buffer)
struct wl_shm_buffer * wl_shm_buffer_ref (struct wl_shm_buffer *buffer)
void wl_shm_buffer_unref (struct wl_shm_buffer *buffer)
struct wl_shm_pool * wl_shm_buffer_ref_pool (struct wl_shm_buffer *buffer)
void wl_shm_buffer_begin_access (struct wl_shm_buffer *buffer)
void wl_shm_buffer_end_access (struct wl_shm_buffer *buffer)</code></pre><h3>Data Fields</h3><p>struct wl_resource * resource int internal_refcount int external_refcount struct wl_client * client struct wl_listener client_destroy_listener int32_t width int32_t height int32_t stride uint32_t format int offset struct wl_shm_pool * pool</p><h2>Detailed Description</h2>
<p>A SHM buffer.</p>
<p><b>wl_shm_buffer</b> provides a helper for accessing the contents of a wl_buffer resource created via the wl_shm interface.</p>

<p>A <b>wl_shm_buffer</b> becomes invalid as soon as its <b>wl_resource</b> is destroyed.</p> <h2>Member Function Documentation</h2> <h3>void wl_shm_buffer_begin_access (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Mark that the given SHM buffer is about to be accessed</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The SHM buffer</p>
<p>An SHM buffer is a memory-mapped file given by the client. According to POSIX, reading from a memory-mapped region that extends off the end of the file will cause a SIGBUS signal to be generated. Normally this would cause the compositor to terminate. In order to make the compositor robust against clients that change the size of the underlying file or lie about its size, you should protect access to the buffer by calling this function before reading from the memory and call <b>wl_shm_buffer_end_access()</b> afterwards. This will install a signal handler for SIGBUS which will prevent the compositor from crashing.</p>

<p>After calling this function the signal handler will remain installed for the lifetime of the compositor process. Note that this function will not work properly if the compositor is also installing its own handler for SIGBUS.</p>

<p>If a SIGBUS signal is received for an address within the range of the SHM pool of the given buffer then the client will be sent an error event when <b>wl_shm_buffer_end_access()</b> is called. If the signal is for an address outside that range then the signal handler will reraise the signal which would will likely cause the compositor to terminate.</p>

<p>It is safe to nest calls to these functions as long as the nested calls are all accessing the same pool. The number of calls to <b>wl_shm_buffer_end_access()</b> must match the number of calls to <b>wl_shm_buffer_begin_access()</b>. These functions are thread-safe and it is allowed to simultaneously access different buffers or the same buffer from multiple threads.</p> <h3>void wl_shm_buffer_end_access (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Ends the access to a buffer started by <b>wl_shm_buffer_begin_access()</b></p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The SHM buffer</p>
<p>This should be called after <b>wl_shm_buffer_begin_access()</b> once the buffer is no longer being accessed. If a SIGBUS signal was generated in-between these two calls then the resource for the given buffer will be sent an error.</p> <h3>void * wl_shm_buffer_get_data (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Get a pointer to the memory for the SHM buffer</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The buffer object</p>
<p>Returns a pointer which can be used to read the data contained in the given SHM buffer.</p>

<p>As this buffer is memory-mapped, reading from it may generate SIGBUS signals. This can happen if the client claims that the buffer is larger than it is or if something truncates the underlying file. To prevent this signal from causing the compositor to crash you should call <b>wl_shm_buffer_begin_access()</b> and <b>wl_shm_buffer_end_access()</b> around code that reads from the memory.</p> <h3>struct <b>wl_shm_buffer</b> * wl_shm_buffer_ref (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Reference a shm_buffer</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The buffer object</p>
<p>Returns a pointer to the buffer and increases the refcount.</p>

<p>The compositor must remember to call <b>wl_shm_buffer_unref()</b> when it no longer needs the reference to ensure proper destruction of the buffer.</p>

<p><b>See also</b></p>
<p><b>wl_shm_buffer_unref</b></p> <h3>struct <b>wl_shm_pool</b> * wl_shm_buffer_ref_pool (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Get a reference to a shm_buffer's <b>shm_pool</b></p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The buffer object</p>
<p>Returns a pointer to a buffer's <b>shm_pool</b> and increases the <b>shm_pool</b> refcount.</p>

<p>The compositor must remember to call <b>wl_shm_pool_unref()</b> when it no longer needs the reference to ensure proper destruction of the pool.</p>

<p><b>See also</b></p>
<p><b>wl_shm_pool_unref</b></p> <h3>void wl_shm_buffer_unref (struct <b>wl_shm_buffer</b> * buffer)</h3>
<p>Unreference a shm_buffer</p>

<p><b>Parameters</b></p>
<p><i>buffer</i> The buffer object</p>
<p>Drops a reference to a buffer object.</p>

<p>This is only necessary if the compositor has explicitly taken a reference with <b>wl_shm_buffer_ref()</b>, otherwise the buffer will be automatically destroyed when appropriate.</p>

<p><b>See also</b></p>
<p><b>wl_shm_buffer_ref</b></p> <h2>Field Documentation</h2> <h3>struct <b>wl_client</b>* wl_shm_buffer::client</h3> <h3>struct <b>wl_listener</b> wl_shm_buffer::client_destroy_listener</h3> <h3>int wl_shm_buffer::external_refcount</h3> <h3>uint32_t wl_shm_buffer::format</h3> <h3>int32_t wl_shm_buffer::height</h3> <h3>int wl_shm_buffer::internal_refcount</h3> <h3>int wl_shm_buffer::offset</h3> <h3>struct <b>wl_shm_pool</b>* wl_shm_buffer::pool</h3> <h3>struct <b>wl_resource</b>* wl_shm_buffer::resource</h3> <h3>int32_t wl_shm_buffer::stride</h3> <h3>int32_t wl_shm_buffer::width</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
