---
title: "imclean(1)"
name: "imclean"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imclean/"
description: "imclean – mail/news garbage cleanup"
---

<p>imclean – mail/news garbage cleanup</p> <h2>SYNOPSIS</h2>
<pre><code>imclean [OPTIONS] [FOLDER] [MSGS...]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imclean</i> command delete all mail/news messages from +trash folder.</p>
<p>If you do not want to delete all messages, specify message numbers.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER</i></dt> 
<dd>Set a folder to be cleaned up. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;. Default value is &quot;+trash&quot;.</dd> 
<dt><i>-S, --sshserver=SERVER</i></dt> 
<dd>SSH port relay server.</dd> 
<dt><i>-n, --noharm={on,off}</i></dt> 
<dd>Do not delete files, show what will be performed.</dd> 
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
</dl> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
