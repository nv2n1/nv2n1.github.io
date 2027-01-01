---
title: "imhist(1)"
name: "imhist"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imhist/"
description: "imhist – treat mail/news history database"
---

<p>imhist – treat mail/news history database</p> <h2>SYNOPSIS</h2>
<pre><code>imhist [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imhist</i> command handles mail/news history database.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-l, --lookup=STRING</i></dt> 
<dd>Look up an entry for specified message-id.</dd> 
<dt><i>-r, --remove=STRING</i></dt> 
<dd>Remove whole information on specified message-id.</dd> 
<dt><i>-m, --msg=STRING</i></dt> 
<dd>Message to be deleted if multiple in database.</dd> 
<dt><i>-d, --dump={on,off}</i></dt> 
<dd>Dump database just for debugging.</dd> 
<dt><i>-a, --add=FOLDER</i></dt> 
<dd>Add information of messages in a specified folder.</dd> 
<dt><i>-s, --subfolders={on,off}</i></dt> 
<dd>Descend sub folders recursively (option for --add).</dd> 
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
