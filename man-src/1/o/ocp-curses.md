---
title: "ocp-curses(1)"
name: "ocp-curses"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocp-curses/"
description: "ocp – music player"
---

<p>ocp – music player</p> <h2>SYNOPSIS</h2>
<pre><code>ocp [ options ] [ playlist ] [ modulename ]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ocp</b> command.</p>
<p><b>ocp</b> is a music player which can play music modules (ahx, mdl, it, s3m, xm, mod), wave, audio CD, qoa, sid, midi, mp3, adlib, flac, ym, and ogg vorbis.</p>
<p>The player has a built-in file selector which can be configured using alt-c.</p>
<p>At any time, press F1 to open the internal help-browser or ALT+k to see a list of the possible short-keys at your current view.</p>
<p>If ran with SDL output mode, some extra graphical effects are available.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show summary of options.</dd> 
<dt>-c</dt> 
<dd>Use specific configuration.</dd> 
<dt>-f</dt> 
<dd>Fileselector settings</dd> 
<dt>-v</dt> 
<dd>Sound settings</dd> 
<dt>-s</dt> 
<dd>Device settings</dd> 
<dt>-p</dt> 
<dd>Quit when playlist is empty.</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>ocp -fl0,r1 -vf2 -spdevpdisk -sr48000 fegolhuz.xm</b></p>
<p>Renders the module to HD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oggenc/">oggenc</a></b>(1), <b><a href="/docs/linux/man/1-flac/">flac</a></b>(1), <b><a href="/docs/linux/man/1-lame/">lame</a></b>(1).</p>
<p>info ocp</p>
<p>/usr/share/doc/ocp</p>
<p>You can find a more detailed document about the original DOS version here at http://www.cubic.org/player/opencp.pdf .</p> <h2>AUTHOR</h2>
<p>Open Cubic Player was written by Niklas Beisert and ported to Linux by Stian Sebastian Skjelstad.</p>
<p>This manual page was written by Alex Myczko &lt;tar@debian.org&gt;, for the Debian project (but may be used by others).</p>
