---
title: "xkbcli-interactive-wayland(1)"
name: "xkbcli-interactive-wayland"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-interactive-wayland/"
description: "xkbcli-interactive-wayland – interactive debugger for Wayland keyboard keymaps"
---

<p><code>xkbcli-interactive-wayland</code> – interactive debugger for Wayland keyboard keymaps</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-interactive-wayland</code></td> <td>[<var>options</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-interactive-wayland</code> is a commandline tool to interactively debug XKB keymaps by listening to Wayland events.</p>
<p>This requires a Wayland compositor to be running.</p>
<p>Press the ⟨Escape⟩ key to exit.</p>
<p>This is a debugging tool, its behavior or output is not guaranteed to be stable.</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--format</code> <var>keymap_format</var></dt> 
<dd>Specify the keymap format (numeric or label, e.g. “v1”)</dd> 
<dt><code>--local-state</code></dt> 
<dd>Enable local state handling and ignore modifiers/layouts state updates from the compositor</dd> 
<dt><code>--keymap</code> [<var>PATH</var>]</dt> 
<dd>Load the XKB keymap from a file instead of the keymap from the compositor. It implies <code>--local-state</code> . If <var>PATH</var> is empty or “-”, read the stdin.</dd> 
<dt><code>--enable-compose</code></dt> 
<dd>Enable Compose functionality</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>-1,</code> <code>--uniline</code></dt> 
<dd>Enable uniline event output</dd> 
<dt><code>--multiline</code></dt> 
<dd>Enable multiline event output</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), xkbcli-interactive-evdev(1), xkbcli-interactive-x11(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
