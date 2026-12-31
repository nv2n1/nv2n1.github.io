---
title: "wl_socket(3)"
name: "wl_socket"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_socket/"
description: "wl_socket"
---

<p>wl_socket</p> <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>int fd int fd_lock struct sockaddr_un addr char lock_addr [UNIX_PATH_MAX+LOCK_SUFFIXLEN] struct wl_list link struct wl_event_source * source char * display_name</p><h2>Field Documentation</h2> <h3>struct sockaddr_un wl_socket::addr</h3> <h3>char* wl_socket::display_name</h3> <h3>int wl_socket::fd</h3> <h3>int wl_socket::fd_lock</h3> <h3>struct <b>wl_list</b> wl_socket::link</h3> <h3>char wl_socket::lock_addr[<b>UNIX_PATH_MAX</b>+<b>LOCK_SUFFIXLEN</b>]</h3> <h3>struct <b>wl_event_source</b>* wl_socket::source</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
