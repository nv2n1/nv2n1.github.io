---
title: "imcd(1)"
name: "imcd"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imcd/"
description: "imcd – change default folder of IM"
---

<p>imcd – change default folder of IM</p> <h2>SYNOPSIS</h2>
<pre><code>imcd [OPTIONS] [FOLDER]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imcd</i> command change the current folder of IM.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Set source folder. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-q, --quiet={on,off}</i></dt> 
<dd>Do not show any messages.</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>--debug=DEBUG_OPTION</i></dt> 
<dd>Print debug messages when running.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.im/Context</dt> 

</dl> <h2>BUGS</h2>
<p>This feature is not well supported by the other im* commands.</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
