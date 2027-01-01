---
title: "immknmz(1)"
name: "immknmz"
section: "1"
letter: "i"
url: "/docs/linux/man/1-immknmz/"
description: "immknmz – make namazu index for mail folders"
---

<p>immknmz – make namazu index for mail folders</p> <h2>SYNOPSIS</h2>
<pre><code>immknmz [OPTIONS] [FOLDERS]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>immknmz</i> command makes namazu index for mail folders.</p>
<p>Folders contained by the ~/Mail/.folders file are used by default. If you want to specify the folders, use the `--src' option.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER,FOLDER...</i></dt> 
<dd>Set source folders. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-g, --gcnmz={on,off}</i></dt> 
<dd>Use gcnmz after mknmz (Garbage Collection for Namazu index).</dd> 
<dt><i>-v, --verbose={on,off}</i></dt> 
<dd>Print verbose messages when running.</dd> 
<dt><i>-t, --timestamp={on,off}</i></dt> 
<dd>Use checking time stamp.</dd> 
<dt><i>-h, --help</i></dt> 
<dd>Display help message and exit.</dd> 
<dt><i>--version</i></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
