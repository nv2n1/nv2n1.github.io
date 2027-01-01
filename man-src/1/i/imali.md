---
title: "imali(1)"
name: "imali"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imali/"
description: "imali – display aliases for mail/news address"
---

<p>imali – display aliases for mail/news address</p> <h2>SYNOPSIS</h2>
<pre><code>imali [OPTIONS] [TARGETS...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imali</i> command searches the named alias files for each of the given aliases. It creates a list of addresses for those aliases, and writes that list on standard output. If <i>targets</i> are omitted, all aliases are displayed.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-H, --host={on,off}</i></dt> 
<dd>Lookup hosts alias file.</dd> 
<dt><i>-f, --file=FILE</i></dt> 
<dd>Use <i>FILE</i> as alias file. Default value is ~/.im/Aliases.</dd> 
<dt><i>-a, --addrbook=FILE</i></dt> 
<dd>Use <i>FILE</i> as addrbook file. Default value is ~/.im/Addrbook.</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--debug=DEBUG_OPTION</i></dt> 
<dd>Print debug messages when running.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
