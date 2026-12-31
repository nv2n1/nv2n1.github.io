---
title: "wl_resource(3)"
name: "wl_resource"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_resource/"
description: "wl_resource"
---

<p>wl_resource</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server.h&gt;</code></pre><h3>Public Member Functions</h3><pre><code>void wl_resource_post_error_vargs (struct wl_resource *resource, uint32_t code, const char *msg, va_list argp)
void wl_resource_post_error (struct wl_resource *resource, uint32_t code, const char *msg,...)
const char * wl_resource_get_class (const struct wl_resource *resource)
const struct wl_interface * wl_resource_get_interface (struct wl_resource *resource)
struct wl_resource * wl_resource_create (struct wl_client *client, const struct wl_interface *interface, int version, uint32_t id)</code></pre><h3>Data Fields</h3><p>struct wl_object object wl_resource_destroy_func_t destroy struct wl_list link struct wl_signal deprecated_destroy_signal struct wl_client * client void * data int version wl_dispatcher_func_t dispatcher struct wl_priv_signal destroy_signal struct wl_signal destroy_signal</p><h2>Member Function Documentation</h2> <h3>struct <b>wl_resource</b> * wl_resource_create (struct <b>wl_client</b> * client, const struct <b>wl_interface</b> * interface, int version, uint32_t id)</h3>
<p>Create a new resource object</p>

<p><b>Parameters</b></p>
<p><i>client</i> The client owner of the new resource.
<br/>
<i>interface</i> The interface of the new resource.
<br/>
<i>version</i> The version of the new resource.
<br/>
<i>id</i> The id of the new resource. If 0, an available id will be used.</p>
<p>Listeners added with <i>wl_client_add_resource_created_listener</i> will be notified at the end of this function.</p> <h3>const char * wl_resource_get_class (const struct <b>wl_resource</b> * resource)</h3>
<p>Retrieve the interface name (class) of a resource object.</p>

<p><b>Parameters</b></p>
<p><i>resource</i> The resource object</p> <h3>const struct <b>wl_interface</b> * wl_resource_get_interface (struct <b>wl_resource</b> * resource)</h3>
<p>Get the interface of a resource object</p>

<p><b>Parameters</b></p>
<p><i>resource</i> The resource object</p>
<p><b>Returns</b></p>
<p>The interface of the object associated with the resource</p>
<p><b>Since</b></p>
<p>1.24</p> <h3>void wl_resource_post_error (struct <b>wl_resource</b> * resource, uint32_t code, const char * msg, ...)</h3>
<p>Post a protocol error</p>

<p><b>Parameters</b></p>
<p><i>resource</i> The resource object
<br/>
<i>code</i> The error code
<br/>
<i>msg</i> The error message format string
<br/>
<i>...</i> The format string arguments</p> <h3>void wl_resource_post_error_vargs (struct <b>wl_resource</b> * resource, uint32_t code, const char * msg, va_list argp)</h3>
<p>Post a protocol error</p>

<p><b>Parameters</b></p>
<p><i>resource</i> The resource object
<br/>
<i>code</i> The error code
<br/>
<i>msg</i> The error message format string
<br/>
<i>argp</i> The format string argument list</p> <h2>Field Documentation</h2> <h3>struct <b>wl_client</b> * wl_resource::client</h3> <h3>void * wl_resource::data</h3> <h3>struct <b>wl_signal</b> wl_resource::deprecated_destroy_signal</h3> <h3><b>wl_resource_destroy_func_t</b> wl_resource::destroy</h3> <h3>struct wl_priv_signal wl_resource::destroy_signal</h3> <h3>struct <b>wl_signal</b> wl_resource::destroy_signal</h3> <h3><b>wl_dispatcher_func_t</b> wl_resource::dispatcher</h3> <h3>struct <b>wl_list</b> wl_resource::link</h3> <h3>struct <b>wl_object</b> wl_resource::object</h3> <h3>int wl_resource::version</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
