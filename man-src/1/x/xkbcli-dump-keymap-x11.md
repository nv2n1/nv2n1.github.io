---
title: "xkbcli-dump-keymap-x11(1)"
name: "xkbcli-dump-keymap-x11"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-dump-keymap-x11/"
description: "xkbcli-dump-keymap-x11 – Debugger for XKB keyboard keymaps on X11"
---

<p><code>xkbcli-dump-keymap-x11</code> – Debugger for XKB keyboard keymaps on X11</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-dump-keymap-x11</code></td> <td>[<var>options</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-dump-keymap-x11</code> is a commandline tool to dump XKB keymaps from X servers.</p>
<p>This requires an X server to be running.</p>
<p>This is a debugging tool, its behavior or output is not guaranteed to be stable.</p>
<dl> 
<dt><code>--format</code> <var>keymap_format</var></dt> 
<dd>Specify the keymap format (numeric or label, e.g. “v1”)</dd> 
<dt><code>--no-pretty</code></dt> 
<dd>Disable pretty-printing for keymap serialization.</dd> 
<dt><code>--drop-unused</code></dt> 
<dd>Disable unused bits serialization.</dd> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), xkbcli-interactive-x11(1), xkbcli-dump-keymap-wayland(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
