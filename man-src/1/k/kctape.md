---
title: "kctape(1)"
name: "kctape"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kctape/"
description: "kctape – handle tape files for KCemu"
---

<p>kctape – handle tape files for KCemu</p> <h2>SYNOPSIS</h2>
<pre><code>kctape -t tapefile [command [command_args]]
kctape --help</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>kctape</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show short help text.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose about what's going on.</dd> 
<dt><b>-t, --tape tapefile</b></dt> 
<dd>tape archive to process.</dd> 
<dt><b>-l, --list</b></dt> 
<dd>List the content of the tapefile.</dd> 
<dt><b>-c, --create</b></dt> 
<dd>Create the specified tapefile.</dd> 
<dt><b>-a, --add file [file ...]</b></dt> 
<dd>Add new file to tapefile (in KC85/3 mode).</dd> 
<dt><b>-1, --add1 file [file ...]</b></dt> 
<dd>Add new file to tapefile (in KC85/1 mode).</dd> 
<dt><b>-r, --remove filename</b></dt> 
<dd>Remove file from tapefile.</dd> 
<dt><b>-x, --extract filename</b></dt> 
<dd>Extract file to stdout or to the file specified by -o.</dd> 
<dt><b>-d, --dump filename</b></dt> 
<dd>Hexdump file from tapefile.</dd> 
<dt><b>-o, --output filename</b></dt> 
<dd>Output file for the extract command.</dd> 
<dt><b>-b, --print-bam</b></dt> 
<dd>Show internal block allocation map.</dd> 
<dt><b>-B, --print-block-list</b></dt> 
<dd>Show internal block list.</dd>
</dl> <h2>SEE ALSO</h2>
<p>kcemu(1x), kc2tap(1), kc2wav(1), kc2img(1), kc2raw(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Torsten Paul &lt;Torsten.Paul@gmx.de&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
