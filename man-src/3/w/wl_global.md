---
title: "wl_global(3)"
name: "wl_global"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_global/"
description: "wl_global"
---

<p>wl_global</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>uint32_t wl_global_get_name (const struct wl_global *global, const struct wl_client *client)
uint32_t wl_global_get_version (const struct wl_global *global)
struct wl_display * wl_global_get_display (const struct wl_global *global)</code></pre><h3>Data Fields</h3><p>struct wl_display * display const struct wl_interface * interface struct wl_list offer_list uint32_t name uint32_t version void * data wl_global_bind_func_t bind wl_global_withdrawn_func_t withdrawn struct wl_list link bool unpublished</p><h2>Member Function Documentation</h2> <h3>struct <b>wl_display</b> * wl_global_get_display (const struct <b>wl_global</b> * global)</h3>
<p>Get the display object for the given global</p>

<p><b>Parameters</b></p>
<p><i>global</i> The global object</p>
<p><b>Returns</b></p>
<p>The display object the global is associated with.</p>
<p><b>Since</b></p>
<p>1.20</p> <h3>uint32_t wl_global_get_name (const struct <b>wl_global</b> * global, const struct <b>wl_client</b> * client)</h3>
<p>Get the name of the global.</p>

<p><b>Parameters</b></p>
<p><i>global</i> The global object.
<br/>
<i>client</i> Client for which to look up the global.</p>
<p><b>Returns</b></p>
<p>The name of the global, or 0 if the global is not visible to the client.</p>
<p><b>Since</b></p>
<p>1.22</p> <h3>uint32_t wl_global_get_version (const struct <b>wl_global</b> * global)</h3>
<p>Get the version of the given global.</p>

<p><b>Parameters</b></p>
<p><i>global</i> The global object.</p>
<p><b>Returns</b></p>
<p>The version advertised by the global.</p>
<p><b>Since</b></p>
<p>1.21</p> <h2>Field Documentation</h2> <h3><b>wl_global_bind_func_t</b> wl_global::bind</h3> <h3>void* wl_global::data</h3> <h3>struct <b>wl_display</b>* wl_global::display</h3> <h3>const struct <b>wl_interface</b>* wl_global::interface</h3> <h3>struct <b>wl_list</b> wl_global::link</h3> <h3>uint32_t wl_global::name</h3> <h3>struct <b>wl_list</b> wl_global::offer_list</h3> <h3>bool wl_global::unpublished</h3> <h3>uint32_t wl_global::version</h3> <h3><b>wl_global_withdrawn_func_t</b> wl_global::withdrawn</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
