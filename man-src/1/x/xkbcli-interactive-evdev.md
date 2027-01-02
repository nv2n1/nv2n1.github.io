---
title: "xkbcli-interactive-evdev(1)"
name: "xkbcli-interactive-evdev"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-interactive-evdev/"
description: "xkbcli-interactive-evdev – interactive debugger for X Keyboard keymaps"
---

<p><code>xkbcli-interactive-evdev</code> – interactive debugger for X Keyboard keymaps</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-interactive-evdev</code></td> <td>[<var>options</var>] [<var>KEYMAP_PATH</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-interactive-evdev</code> is a commandline tool to interactively debug XKB keymaps by listening to /dev/input/eventX evdev devices.</p>
<p><code>xkbcli-interactive-evdev</code> requires permission to open the evdev device nodes. This usually requires being the “root” user or belonging to the “input” group.</p>
<p>Press the ⟨Escape⟩ key to exit.</p>
<p>This is a debugging tool, its behavior or output is not guaranteed to be stable.</p>
<dl> 
<dt><var>KEYMAP_PATH</var></dt> 
<dd>Path to a keymap file, or “-” to read the standard input</dd> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>--include</code> <var>PATH</var></dt> 
<dd>Add the given path to the include path list. This option is order-dependent, include paths given first are searched first. If an include path is given, the default include path list is not used. Use <code>--include-defaults</code> to add the default include paths.</dd> 
<dt><code>--include-defaults</code></dt> 
<dd>Add the default set of include directories. This option is order-dependent, include paths given first are searched first.</dd> 
<dt><code>--format</code> <var>keymap_format</var></dt> 
<dd>Specify the keymap format (numeric or label, e.g. “v1”)</dd> 
<dt><code>--rules</code> <var>rules</var></dt> 
<dd>The XKB ruleset</dd> 
<dt><code>--model</code> <var>model</var></dt> 
<dd>The XKB model</dd> 
<dt><code>--layout</code> <var>layout</var></dt> 
<dd>The XKB layout</dd> 
<dt><code>--variant</code> <var>variant</var></dt> 
<dd>The XKB layout variant</dd> 
<dt><code>--option</code> <var>options</var></dt> 
<dd>The XKB options</dd> 
<dt><code>--enable-environment-names</code></dt> 
<dd>Allow to set the default RMLVO values via the following environment variables: <ul> <li><code>XKB_DEFAULT_RULES</code></li> <li><code>XKB_DEFAULT_MODEL</code></li> <li><code>XKB_DEFAULT_LAYOUT</code></li> <li><code>XKB_DEFAULT_VARIANT</code></li> <li><code>XKB_DEFAULT_OPTIONS</code></li> </ul> Note that this option may affect the default values of the previous options.</dd> 
<dt><code>--keymap</code> <var>file</var></dt> 
<dd>Specify a keymap path. This option is mutually exclusive with the RMLVO options.</dd> 
<dt><code>--enable-compose</code></dt> 
<dd>Enable Compose functionality</dd> 
<dt><code>--consumed-mode</code> {xkb|gtk}</dt> 
<dd>Set the consumed modifiers mode (default: xkb)</dd> 
<dt><code>--without-x11-offset</code></dt> 
<dd>Don't add an offset of 8 when converting an evdev keycode to an XKB keycode. You probably don't want this option.</dd> 
<dt><code>--report-state-changes</code></dt> 
<dd>Report changes to the keyboard state</dd> 
<dt><code>-1,</code> <code>--uniline</code></dt> 
<dd>Enable uniline event output.</dd> 
<dt><code>--multiline</code></dt> 
<dd>Enable multiline event output.</dd> 
<dt><code>--short</code></dt> 
<dd>Print shorter event output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), xkbcli-interactive-wayland(1), xkbcli-interactive-x11(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
