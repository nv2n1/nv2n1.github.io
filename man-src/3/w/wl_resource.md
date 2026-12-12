---
title: "wl_resource(3)"
name: "wl_resource"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_resource/"
description: "wl_resource -"
---

wl_resource -

<h2>Synopsis</h2>



<h3>Public Attributes</h3>

<pre><code>struct wl_object object
wl_resource_destroy_func_t destroy
struct wl_list link
struct wl_signal destroy_signal
struct wl_client * client
void * data
int version
wl_dispatcher_func_t dispatcher
</code></pre>

<h2>Author</h2>

Generated automatically by Doxygen for Wayland from the source code.
