---
title: "dnonblock.h(3)"
name: "dnonblock-h"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnonblock-h/"
description: "dnonblock.h – Contains a single function used to change a file descriptor to non-blocking mode using fcntl()."
---

<p>dnonblock.h – Contains a single function used to change a file descriptor to non-blocking mode using fcntl().</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>int daemon_nonblock (int fd, int b) Change the passed file descriptor to non-blocking or blocking mode, depending on b.</p><h2>Detailed Description</h2>
<p>Contains a single function used to change a file descriptor to non-blocking mode using fcntl().</p>

<p>Definition in file <b>dnonblock.h</b>.</p> <h2>Function Documentation</h2> <h3>int daemon_nonblock (int fd, int b)</h3>
<p>Change the passed file descriptor to non-blocking or blocking mode, depending on b.</p>
<p><b>Parameters</b></p>
<p><i>fd</i> The file descriptor to manipulation
<br/>
<i>b</i> TRUE if non-blocking mode should be enabled, FALSE if it should be disabled</p>
<p><b>Returns</b></p>
<p>Zero on success, nonzero on failure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libdaemon from the source code.</p>
