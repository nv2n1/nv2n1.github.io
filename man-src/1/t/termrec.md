---
title: "termrec(1)"
name: "termrec"
section: "1"
letter: "t"
url: "/docs/linux/man/1-termrec/"
description: "termrec – a tty recorder"
---

<p>termrec – a tty recorder</p> <h2>SYNOPSIS</h2>
<pre><code>termrec [-f format] [-e command] [outfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>Termrec</b> is a tty recorder; it can record the output of any text mode program which you can then replay with <b>termplay</b>, <b>ttyplay</b>, <b>ipbt</b>, <b>ttyplayer</b>, <b>nh-recorder</b>, <b>asciinema</b> or similar.</p>
<p>If <i>outfile</i> ends in <b>.gz</b>, <b>.xz</b>, <b>.bz2</b> or <b>.zst</b>, the data will be appropriately compressed.</p>
<p>If no <i>outfile</i> is given, <b>termrec</b> will produce a name like 2008-11-27.13-02-42.ttyrec.bz2</p>
<p>You can write directly to some remote URLs, such as <b>tcp://</b><i>host</i><b>:</b><i>port</i> but that's usually of little use.</p> <h3>Options:</h3>
<dl> 
<dt><b>-f</b> <i>format</i>, <b>--format</b></dt> 
<dd>You can specify a format other than ttyrec. Those available are:</dd>
</dl> <dl> 
<dt>ansi</dt> 
<dd>No timing data. This is same as the output of <b><a href="/docs/linux/man/1-script/">script</a></b>(1).</dd> 
<dt>ttyrec</dt> 
<dd>Compatible with <b>ttyrec</b> by Satoru Takabayashi.</dd> 
<dt>nh-recorder</dt> 
<dd>Compatible with <b>nh-recorder</b> by Helge Dennhardt.</dd> 
<dt>asciicast</dt> 
<dd>Compatible with <b>asciinema</b> by Marcin Kulik; format v2.</dd> 
<dt>asciicast-v1</dt> 
<dd>Likewise, format v1.</dd>
</dl> 
<dl> 
<dt><b>-e</b> <i>command</i>, <b>--exec</b></dt> 
<dd>Runs a <i>command</i> instead of spawning a shell and records its output.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Inhibits noting info about your terminal size and UTFness. This data is usually a good thing, but can confuse some programs. Also note that none of the formats provides a way to mark which exactly charset you use -- only if it's UTF-8 or one of ancient ones.</dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>If the output file exists, it will be appended instead being overwritten.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows a short explanation of parameters.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SHELL</dt> 
<dd>Unless <b>-e</b> is given, this will be the shell spawned, falling back to <b>/bin/sh</b> if not set. On Windows, COMSPEC is used instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>termplay</b>(1), <b>termtime</b>(1), <b>termcat</b>(1).</p>
