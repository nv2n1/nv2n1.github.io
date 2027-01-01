---
title: "immv(1)"
name: "immv"
section: "1"
letter: "i"
url: "/docs/linux/man/1-immv/"
description: "immv – file mail/news message in other folders"
---

<p>immv – file mail/news message in other folders</p> <h2>SYNOPSIS</h2>
<pre><code>immv [OPTIONS] FOLDER... MSGS...</code></pre><h2>DESCRIPTION</h2>
<p>The <i>immv</i> command moves messages from the source folder to the destination folders.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Set source folder. Default value is &quot;+inbox&quot;.</dd> 
<dt><i>-d, --dst=FOLDER,FOLDER...</i></dt> 
<dd>Set destination folders. &quot;--dst=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-l, --link={on,off}</i></dt> 
<dd>Remain original msg in src folder.</dd> 
<dt><i>-S, --sshserver=SERVER</i></dt> 
<dd>SSH port relay server.</dd> 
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
