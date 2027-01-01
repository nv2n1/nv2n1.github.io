---
title: "imtar(1)"
name: "imtar"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imtar/"
description: "imtar – archiving utility for mail/news messages"
---

<p>imtar – archiving utility for mail/news messages</p> <h2>SYNOPSIS</h2>
<pre><code>imtar [OPTIONS] [FOLDER] [MSGS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imtar</i> command is an archiving utility for mail/news messages.</p>
<p>Messages are converted into a single MMDF file (&quot;^A^A^A^A&quot; + MSG + &quot;^A^A^A^A&quot;, &quot;^A^A^A^A&quot; + MSG + &quot;^A^A^A^A&quot;, ...). You can extract messages by the <i>imget</i> command.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Set source folder. Default value is &quot;+inbox&quot;. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-d, --dst=STRING</i></dt> 
<dd>Destination MMDF file. Default value is &quot;./msgbox&quot;.</dd> 
<dt><i>-n, --noharm={on,off}</i></dt> 
<dd>No operation. Show what will happen.</dd> 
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
