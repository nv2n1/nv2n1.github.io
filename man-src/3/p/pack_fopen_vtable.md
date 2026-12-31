---
title: "pack_fopen_vtable(3)"
name: "pack_fopen_vtable"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fopen_vtable/"
description: "pack_fopen_vtable – Allegro game programming library."
---

<p>pack_fopen_vtable – Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
PACKFILE *pack_fopen_vtable(const PACKFILE_VTABLE *vtable, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Creates a new packfile structure that uses the functions specified in the vtable instead of the standard functions. The data pointer by `vtable' and `userdata' must remain available for the lifetime of the created packfile.</p>
<p>While the created packfile structure can be used with other Allegro functions, there are two limitations. First, opening chunks using pack_fopen_chunk() on top of the returned packfile is not possible at this time. And packfile_password() does not have any effect on packfiles opened with pack_fopen_vtable().</p> <h2>RETURN VALUE</h2>
<p>On success, it returns a pointer to a PACKFILE structure, and on error it returns NULL and stores an error code in `errno'.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>packfile_password</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
