---
title: "slstatus(1)"
name: "slstatus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slstatus/"
description: "slstatus – suckless status"
---

<p><code>slstatus</code> – suckless status</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>slstatus</code></td> <td>[<code>-s</code>] [<code>-1</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>slstatus</code> is a small tool for providing system status information to other programs over the EWMH <i>WM_NAME</i> property of the root window (used by dwm(1)) or standard input/output. It is designed to be as efficient as possible by only issuing the minimum of system calls required.</p>
<p>By default, <code>slstatus</code> outputs to WM_NAME.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print version information to stderr, then exit.</dd> 
<dt><code>-s</code></dt> 
<dd>Write to stdout instead of WM_NAME.</dd> 
<dt><code>-1</code></dt> 
<dd>Write once to stdout and quit.</dd>
</dl> <h2>CUSTOMIZATION</h2>
<p><code>slstatus</code> can be customized by creating a custom config.h and (re)compiling the source code. This keeps it fast, secure and simple.</p> <h2>SIGNALS</h2>
<p><code>slstatus</code> responds to the following signals:</p>

<dl> 
<dt>USR1</dt> 
<dd>Triggers an instant redraw.</dd>
</dl> <h2>AUTHORS</h2>
<p>See the LICENSE file for the authors.</p> <h2>SEE ALSO</h2>
<p>dwm(1)</p>
