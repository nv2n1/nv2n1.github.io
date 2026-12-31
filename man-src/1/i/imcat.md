---

title: "imcat(1)"
name: "imcat"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imcat/"
description: "imcat – display mail/news message"
---

<p>imcat – display mail/news message</p> <h2>SYNOPSIS</h2>
<pre><code>imcat [OPTIONS] [FOLDER] MSG</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imcat</i> command shows the contents of the mail/news message stored in a folder.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Folder name. Default value is &quot;+inbox&quot;. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-j, --join={on,off}</i></dt> 
<dd>Join partial messages.</dd> 
<dt><i>-b, --boundary={on,off}</i></dt> 
<dd>Print start boundary for Mew version 1.x.</dd> 
<dt><i>-S, --sshserver=SERVER</i></dt> 
<dd>SSH port relay server.</dd> 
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
