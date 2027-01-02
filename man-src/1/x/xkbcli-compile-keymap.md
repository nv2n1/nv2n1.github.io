---
title: "xkbcli-compile-keymap(1)"
name: "xkbcli-compile-keymap"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-compile-keymap/"
description: "xkbcli-compile-keymap – compile an X Keyboard keymap"
---

<p><code>xkbcli-compile-keymap</code> – compile an X Keyboard keymap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-compile-keymap</code></td> <td>[<var>options</var>] [<var>KEYMAP_PATH</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-compile-keymap</code> compiles and prints a keymap based on the given options.</p>
<dl> 
<dt><var>KEYMAP_PATH</var></dt> 
<dd>Path to a keymap file, or “-” to read the standard input</dd> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>--test</code></dt> 
<dd>Test compilation but do not print the keymap</dd> 
<dt><code>--rmlvo</code></dt> 
<dd>Print the full RMLVO with the defaults filled in for missing elements in YAML format</dd> 
<dt><code>--kccgst</code></dt> 
<dd>Print a keymap which only includes the KcCGST component names instead of the full keymap</dd> 
<dt><code>--kccgst-yaml</code></dt> 
<dd>Print the KcCGST component names in YAML format.</dd> 
<dt><code>--modmaps</code></dt> 
<dd>Print real and virtual key modmaps and modifiers encodings in YAML format.</dd> 
<dt><code>--include</code> <var>PATH</var></dt> 
<dd>Add the given path to the include path list. This option is order-dependent, include paths given first are searched first. If an include path is given, the default include path list is not used. Use <code>--include-defaults</code> to add the default include paths.</dd> 
<dt><code>--include-defaults</code></dt> 
<dd>Add the default set of include directories. This option is order-dependent, include paths given first are searched first.</dd> 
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
<dt><code>--keymap</code> [<var>PATH</var>], <code>--from-xkb</code> [<var>PATH</var>]</dt> 
<dd>Load the XKB keymap from a file, ignore RMLVO options. If <var>PATH</var> is empty or “-”, read the stdin.</dd> 
<dt><code>--rules</code> <var>rules</var></dt> 
<dd>The XKB ruleset</dd> 
<dt><code>--model</code> <var>model</var></dt> 
<dd>The XKB model</dd> 
<dt><code>--layout</code> <var>layout</var></dt> 
<dd>The XKB layout</dd> 
<dt><code>--variant</code> <var>variant</var></dt> 
<dd>The XKB layout variant</dd> 
<dt><code>--options</code> <var>options</var></dt> 
<dd>The XKB options</dd> 
<dt><code>--enable-environment-names</code></dt> 
<dd>Allow to set the default RMLVO values via the following environment variables: <ul> <li><code>XKB_DEFAULT_RULES</code></li> <li><code>XKB_DEFAULT_MODEL</code></li> <li><code>XKB_DEFAULT_LAYOUT</code></li> <li><code>XKB_DEFAULT_VARIANT</code></li> <li><code>XKB_DEFAULT_OPTIONS</code></li> </ul> Note that this option may affect the default values of the previous options.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
