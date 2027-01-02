---
title: "xkbcli-list(1)"
name: "xkbcli-list"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-list/"
description: "xkbcli-list – list available X Keyboard models, layouts, variants and options"
---

<p><code>xkbcli-list</code> – list available X Keyboard models, layouts, variants and options</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-list</code></td> <td>[/path/to/xkbbase [/path/to/xkbbase] ...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>List available model, layout, variant and option (MLVO) values from the XKB registry. The output is in YAML 1.2 format.</p>
<p>Positional arguments are treated as XKB base directory installations.</p>
<dl> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Increase verbosity, use multiple times for debugging output</dd> 
<dt><code>--ruleset</code> <var>name</var></dt> 
<dd>Load the ruleset with the given name</dd> 
<dt><code>--skip-default-paths</code></dt> 
<dd>Do not load the default XKB include paths</dd> 
<dt><code>--load-exotic</code></dt> 
<dd>Load exotic (extra) layouts</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
