---
title: "imls(1)"
name: "imls"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imls/"
description: "imls – list up the contents of the folder"
---

<p>imls – list up the contents of the folder</p> <h2>SYNOPSIS</h2>
<pre><code>imls [OPTIONS] [FOLDER] [RANGE]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>imls</i> command produces a one line per message listing of the specified folder or mail/news messages.</p>
<p>This command is provided by IM (Internet Message).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-s, --src=FOLDER,FOLDER...</i></dt> 
<dd>Folder name. Default value is &quot;+inbox&quot;. &quot;--src=+xxx&quot; is equivalent to &quot;+xxx&quot;.</dd> 
<dt><i>-f, --form=STRING</i></dt> 
<dd>Scan format. Default value is &quot;%+5n %m%d %-14A %S || %b&quot;.</dd> 
<dt><i>-b, --buffer={on,off}</i></dt> 
<dd>Make output data buffered.</dd> 
<dt><i>-j, --jissafe={on,off}</i></dt> 
<dd>Safe manner for JIS. Default value is &quot;on&quot;.</dd> 
<dt><i>-w, --width=NUM</i></dt> 
<dd>Width of result for scan listings. Default value is 80.</dd> 
<dt><i>-t, --thread={on,off}</i></dt> 
<dd>Make threads.</dd> 
<dt><i>-i, --indent=NUM</i></dt> 
<dd>Width of thread indent. Default value is 2.</dd> 
<dt><i>-g, --grep=STRING</i></dt> 
<dd>Grep pattern for vscan.</dd> 
<dt><i>-n, --namazu={on,off}</i></dt> 
<dd>Use namazu for vscan.</dd> 
<dt><i>-c, --casefold={on,off}</i></dt> 
<dd>Case sensitivity. Default value is &quot;on&quot;. (This option affects both fieldname and pattern.)</dd> 
<dt><i>-d, --delimiter=STRING</i></dt> 
<dd>Mail header delimiter. Default value is &quot;\n\n|\n----\n&quot;.</dd> 
<dt><i>-D, --dupchecktarget=STRING</i></dt> 
<dd>Duplicate check target ('none', 'message-id', or 'message-id+subject'). Default value is &quot;message-id&quot;.</dd> 
<dt><i>-x, --mimedecodequoted={on,off}</i></dt> 
<dd>Decode broken mime-encoded strings.</dd> 
<dt><i>-S, --sshserver=SERVER</i></dt> 
<dd>SSH port relay server.</dd> 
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
