---
title: "imsort(1)"
name: "imsort"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imsort/"
description: "imsort – sort mail/news messages"
---

<p>imsort – sort mail/news messages</p> <h2>SYNOPSIS</h2>
<pre><code>imsort [OPTIONS] FOLDER [MSGS...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imsort</i> command sorts mail/news messages in a folder.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Set source folder. Default value is &quot;+inbox&quot;. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-f, --field=STRING</i></dt> 
<dd>Sort by the specified field. Default value is &quot;date&quot;.</dd> 
<dt><i>-m, --mode=STRING</i></dt> 
<dd>Set sort mode to date, num, text or ml. Default value is &quot;date&quot;.</dd> 
<dt><i>-n, --noharm={on,off}</i></dt> 
<dd>Display the commands but do not actually execute them.</dd> 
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
