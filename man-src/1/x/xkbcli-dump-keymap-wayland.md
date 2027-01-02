---
title: "xkbcli-dump-keymap-wayland(1)"
name: "xkbcli-dump-keymap-wayland"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-dump-keymap-wayland/"
description: "xkbcli-dump-keymap-wayland – Debugger for XKB keyboard keymaps on Wayland"
---

<p><code>xkbcli-dump-keymap-wayland</code> – Debugger for XKB keyboard keymaps on Wayland</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-dump-keymap-wayland</code></td> <td>[<var>options</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-dump-keymap-wayland</code> is a commandline tool to dump XKB keymaps from Wayland compositor.</p>
<p>This requires a Wayland compositor to be running.</p>
<p>This is a debugging tool, its behavior or output is not guaranteed to be stable.</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>--input-format</code> <var>keymap_format</var></dt> 
<dd>The keymap format (numeric or label, e.g. “v1”) for parsing</dd> 
<dt><code>--output-format</code> <var>keymap_format</var></dt> 
<dd>The keymap format (numeric or label, e.g. “v1”) for serializing</dd> 
<dt><code>--format</code> <var>keymap_format</var></dt> 
<dd>The keymap format (numeric or label, e.g. “v1”) for both parsing and serializing</dd> 
<dt><code>--no-pretty</code></dt> 
<dd>Disable pretty-printing for keymap serialization.</dd> 
<dt><code>--drop-unused</code></dt> 
<dd>Disable unused bits serialization.</dd> 
<dt><code>--raw</code></dt> 
<dd>Print the raw keymap, without parsing it.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), xkbcli-interactive-wayland(1), xkbcli-dump-keymap-x11(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
