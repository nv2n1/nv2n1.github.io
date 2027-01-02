---
title: "passt-repair(1)"
name: "passt-repair"
section: "1"
letter: "p"
url: "/docs/linux/man/1-passt-repair/"
description: "passt-repair – Helper setting TCP_REPAIR socket options for passt(1)"
---

<p><b>passt-repair</b> - Helper setting TCP_REPAIR socket options for <b>passt</b>(1)</p>
 <h2>SYNOPSIS</h2>
<pre><code>passt-repair PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>passt-repair</b> is a privileged helper setting and clearing repair mode on TCP sockets on behalf of <b>passt</b>(1), as instructed via single-byte commands over a UNIX domain socket.</p>
<p>It can be used to migrate TCP connections between guests without granting additional capabilities to <b>passt</b>(1) itself: to migrate TCP connections, <b>passt</b>(1) leverages repair mode, which needs the <b>CAP_NET_ADMIN</b> capability (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)) to be set or cleared.</p>
<p>If <i>PATH</i> represents a UNIX domain socket, <b>passt-repair</b>(1) attempts to connect to it. If it is a directory, <b>passt-repair</b>(1) waits until a file ending with <i>.repair</i> appears in it, and then attempts to connect to it.</p>
 <h2>PROTOCOL</h2>
<p><b>passt-repair</b>(1) connects to <b>passt</b>(1) using the socket specified via <i>--repair-path</i> option in <b>passt</b>(1) itself. By default, the name is the same as the UNIX domain socket used for guest communication, suffixed by <i>.repair</i>.</p>
<p>The messages consist of one 8-bit signed integer that can be <i>TCP_REPAIR_ON</i> (1), <i>TCP_REPAIR_OFF</i> (0), or <i>TCP_REPAIR_OFF_NO_WP</i> (-1), as defined by the Linux kernel user API, and one to SCM_MAX_FD (253) sockets as SCM_RIGHTS (see <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)) ancillary message, sent by the server, <b>passt</b>(1).</p>
<p>The client, <b>passt-repair</b>(1), replies with the same byte (and no ancillary message) to indicate success, and closes the connection on failure.</p>
<p>The server closes the connection on error or completion.</p>
 <h2>NOTES</h2>
<p><b>passt-repair</b>(1) can be granted the <b>CAP_NET_ADMIN</b> capability (preferred, as it limits privileges to the strictly necessary ones), or it can be run as root.</p>
 <h2>AUTHOR</h2>
<p>Stefano Brivio &lt;sbrivio@redhat.com&gt;.</p>
 <h2>REPORTING BUGS</h2>
<p>Please report issues on the bug tracker at https://bugs.passt.top/, or send a message to the passt-user@passt.top mailing list, see https://lists.passt.top/.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2025 Red Hat GmbH.</p>
<p><b>passt-repair</b> is free software: you can redistribute them and/or modify them under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version.</p>
 <h2>SEE ALSO</h2>
<p><b>passt</b>(1), <b><a href="/docs/linux/man/1-qemu/">qemu</a></b>(1), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7).</p>
