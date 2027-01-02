---
title: "xkbcli-compile-compose(1)"
name: "xkbcli-compile-compose"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcli-compile-compose/"
description: "xkbcli-compile-compose – compile an X Keyboard Compose file"
---

<p><code>xkbcli-compile-compose</code> – compile an X Keyboard Compose file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkbcli-compile-compose</code></td> <td>[<var>options</var>] [<var>COMPOSE_FILE</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>xkbcli-compile-compose</code> compile and print a Compose file based on the given options</p>
<dl> 
<dt><var>COMPOSE_FILE</var></dt> 
<dd>Path to the compose file to load, or “-” to read the standard input</dd> 
<dt><code>--help</code></dt> 
<dd>Print help and exit</dd> 
<dt><code>--verbose</code></dt> 
<dd>Enable verbose debugging output</dd> 
<dt><code>--file</code> <var>FILE</var></dt> 
<dd>Specify a Compose file to load, or “-” to read the standard input. <p>DEPRECATED: add the file path without the flag.</p> </dd> 
<dt><code>--locale</code> <var>LOCALE</var></dt> 
<dd>Specify the locale directly, instead of relying on the environment variables LC_ALL, LC_TYPE and LANG.</dd> 
<dt><code>--test</code></dt> 
<dd>Test compilation but do not print the Compose file</dd>
</dl> <h2>SEE ALSO</h2>
<p>xkbcli(1), <a href="/docs/linux/man/5-compose/">Compose</a>(5), <a href="https://xkbcommon.org">The libxkbcommon online documentation</a></p>
