---
title: "hocon(1)"
name: "hocon"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hocon/"
description: "hocon – manipulate HOCON files"
---

<p>hocon – manipulate HOCON files</p> <h2>SYNOPSIS</h2>
<pre><code>hocon [options] {get,set,unset} PATH [VALUE]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hocon</b>(1) command can be used to get and set values on HOCON files. HOCON (Human-Optimized Config Object Notation) is a data format with the semantics of JSON, but more convenient as a human-editable config file format.</p>
 <h2>EXAMPLES</h2>
<p><b>hocon -i settings.conf -o new_settings.conf set some.nested.value 42</b></p>
<p><b>hocon -f settings.conf set some.nested.value 42</b></p>
<p><b>cat settings.conf | hocon get some.nested.value</b></p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>get</b><i> PATH</i></dt> 
<dd>Returns the value at the given path</dd> 
<dt><b>set</b><i> PATH</i><b> </b><i>VALUE</i></dt> 
<dd>Sets or adds the given value at the given path</dd> 
<dt><b>unset</b><i> PATH</i></dt> 
<dd>Removes the value at the given path</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--in-file</b> <i>HOCON_FILE</i></dt> 
<dd>HOCON file to read/modify. If omitted, STDIN assumed</dd> 
<dt><b>-o</b>, <b>--out-file</b> <i>HOCON_FILE</i></dt> 
<dd>File to be written to. If omitted, STDOUT assumed</dd> 
<dt><b>-f</b>, <b>--file</b> <i>HOCON_FILE</i></dt> 
<dd>File to read/write to. Equivalent to setting <b>-i</b>/<b>-o</b> to the same file</dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Output values from the 'get' subcommand in JSON format</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show usage help.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The informal specification for HOCON is available at https://github.com/typesafehub/config/blob/master/HOCON.md .</p>
 <h2>AUTHOR</h2>
<p><b>ruby-hocon</b> was written by Chris Price, Wayne Warren, Preben Ingvaldsen, Joe Pinsonault, Kevin Corcoran and Jane Lu, based on the Typesafe Config Java library and distributed under the Apache License, Version 2.0.</p>
<p>The original Typesafe Config Java library was written by Typesafe Inc and distributed under the Apache License, 2.0.</p>
<p>This manpage was written by Apollon Oikonomopoulos &lt;apoikos@debian.org&gt; for the Debian project, but may be used by others.</p>
