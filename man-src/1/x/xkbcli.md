---
title: "xkbcli(1)"
name: "xkbcli"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli/"
description: "xkbcli – tool to interact with X Keyboard keymaps"
---

<p><code>xkbcli</code> – tool to interact with X Keyboard keymaps</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli</code></td> <td><var>command</var> [arguments]</td> </tr>
</table><table> <tr> <td><code>xkbcli</code></td> <td>[<code>--help</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli</code> is a commandline tool to query, compile and test XKB keymaps, layouts and other elements.</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--version</code></dt> 
<dd>Print the version and exit</dd>
</dl> <h3>COMMANDS</h3>
<dl> 
<dt><code>compile-keymap</code></dt> 
<dd>Compile an XKB keymap, see xkbcli-compile-keymap(1)</dd> 
<dt><code>compile-compose</code></dt> 
<dd>Compile a compose file, see xkbcli-compile-compose(1)</dd> 
<dt><code>how-to-type</code></dt> 
<dd>Show how to type a given Unicode codepoint, see xkbcli-how-to-type(1)</dd> 
<dt><code>interactive</code></dt> 
<dd>Interactive debugger for XKB keymaps that automatically select from the following backends, if available: Wayland, X11 and evdev. See the corresponding entries hereinafter.</dd> 
<dt><code>interactive-evdev</code></dt> 
<dd>Interactive debugger for XKB keymaps for evdev, see xkbcli-interactive-evdev(1)</dd> 
<dt><code>interactive-wayland</code></dt> 
<dd>Interactive debugger for XKB keymaps for Wayland, see xkbcli-interactive-wayland(1)</dd> 
<dt><code>interactive-x11</code></dt> 
<dd>Interactive debugger for XKB keymaps for X11, see xkbcli-interactive-x11(1)</dd> 
<dt><code>dump-keymap</code></dt> 
<dd>Dump a XKB keymap from a Wayland or X11 compositor, see the corresponding entries hereinafter.</dd> 
<dt><code>dump-keymap-wayland</code></dt> 
<dd>Dump a XKB keymap from a Wayland compositor, see xkbcli-dump-keymap-wayland(1)</dd> 
<dt><code>dump-keymap-x11</code></dt> 
<dd>Dump a XKB keymap from an X server, see xkbcli-dump-keymap-x11(1)</dd> 
<dt><code>list</code></dt> 
<dd>List available layouts and more, see xkbcli-list(1)</dd>
</dl>
<p>Note that not all tools may be available on your system.</p> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>exited successfully</dd> 
<dt>1</dt> 
<dd>an error occured</dd> 
<dt>2</dt> 
<dd>program was called with invalid arguments</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
