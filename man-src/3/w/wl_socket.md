---
title: "wl_socket(3)"
name: "wl_socket"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_socket/"
description: "wl_socket(3) Linux manual page"
---

wl_socket -

<h2>Synopsis</h2>



<h3>Public Attributes</h3>

<pre><code>int fd
int fd_lock
struct sockaddr_un addr
char lock_addr [UNIX_PATH_MAX+LOCK_SUFFIXLEN]
struct wl_list link
struct wl_event_source * source
</code></pre>

<h2>Author</h2>

Generated automatically by Doxygen for Wayland from the source code.
