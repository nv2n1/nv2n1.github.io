---
title: "libwget-console(3)"
name: "libwget-console"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-console/"
description: "libwget-console – Console functions"
---

<p>libwget-console – Console functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>void wget_console_set_fg_color (WGET_GCC_UNUSED wget_console_color colorid)
void wget_console_reset_fg_color (void)
int wget_console_init (void)
int wget_console_deinit (void)</code></pre><h2>Detailed Description</h2>
<p>Routines to address console controls like cursor positioning, fg+bg colors, ...</p> <h2>Function Documentation</h2> <h3>void wget_console_set_fg_color (WGET_GCC_UNUSED wget_console_color colorid)</h3>
<p><b>Parameters</b></p>
<p><i>colorid</i> Number of foreground/text color to set</p>
<p>Sets the console foreground (text) color.</p> <h3>void wget_console_reset_fg_color (void )</h3>
<p>Resets the console foreground (text) color.</p> <h3>int wget_console_init (void )</h3>
<p><b>Returns</b></p>
<p>0 on success, or -1 on error</p>
<p>Initializes the console.</p> <h3>int wget_console_deinit (void )</h3>
<p><b>Returns</b></p>
<p>0 on success, or -1 on error</p>
<p>Deinitializes the console.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
