---
title: "termplay(1)"
name: "termplay"
section: "1"
letter: "t"
url: "/docs/linux/man/1-termplay/"
description: "termplay – replay a ttyrec \"video\""
---

<p>termplay – replay a ttyrec &quot;video&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>termplay file</code></pre><h2>DESCRIPTION</h2>
<p><b>Termplay</b> can play back ttyrec recordings, like those produced by <b>termrec</b>, <b>ttyrec</b>, services like nethack.alt.org or crawl.akrasiacs.org and so on.</p>
<p>Certain non-file streams can be played as well, such as:</p>
<dl> 
<dt>file://</dt> 
 
<dt>tcp://</dt> 
 
<dt>telnet:// (e.g. telnet://towel.blinkenlights.nl)</dt> 
 
<dt>termcast:// (e.g. termcast://termcast.org/SplatTV)</dt> 
 
<dt>anything directly downloadable via CURL (https://, etc)</dt> 

</dl> <h3>Keys available during replay:</h3>
<dl> 
<dt><b>space</b></dt> 
<dd>pause/resume</dd> 
<dt><b>enter</b></dt> 
<dd>advance by a single frame</dd> 
<dt><b>-</b>, <b>S</b></dt> 
<dd>slow down (by half)</dd> 
<dt><b>+</b>, <b>F</b></dt> 
<dd>speed up (2x, then 4x, ...)</dd> 
<dt><b>1</b></dt> 
<dd>reset speed to 1.0</dd> 
<dt><b>left arrow</b>/<b>down arrow</b>/<b>PgDn</b></dt> 
<dd>rewind by 10sec/1min/10min</dd> 
<dt><b>right arrow</b>/<b>up arrow</b>/<b>PgUp</b></dt> 
<dd>skip 10sec/1min/10min</dd> 
<dt><b>R</b></dt> 
<dd>rewind to beginning</dd> 
<dt><b>Q</b></dt> 
<dd>quit <b>termplay</b></dd>
</dl> <h3>Options:</h3>
<dl> 
<dt><b>-f</b> <i>format</i>, <b>--format</b></dt> 
<dd>Here you specify the format. Those available are:</dd>
</dl> <dl> 
<dt>baudrate</dt> 
<dd>The data will be replayed at 2400 baud.</dd> 
<dt>ttyrec</dt> 
<dd>Compatible with <b>ttyrec</b> by Satoru Takabayashi.</dd> 
<dt>nh-recorder</dt> 
<dd>Compatible with <b>nh-recorder</b> by Helge Dennhardt.</dd> 
<dt>dosrecorder</dt> 
<dd>Compatible with <b>DosRecorder</b>.</dd> 
<dt>asciicast</dt> 
<dd>Compatible with <b>asciinema</b> by Marcin Kulik, formats v1 and v2.</dd> 
<dt>live</dt> 
<dd>The data is assumed to be played at the same timing as it arrives. This is useful for watching termcasts, etc -- giving you the ability to rewind to an interesting moment. Trying to use this on a real file will blast its whole contents right into your face, beware!</dd> 
<dt>auto (default)</dt> 
<dd>This pseudo-format will make <b>termplay</b> try to guess the format, currently only between <b>ttyrec</b>, <b>asciicast</b> and <b>live</b>. Caveats about <b>live</b> blasting the whole file right away apply!</dd>
</dl> 
<dl> 
<dt><b>-s</b> <i>X</i>, <b>--speed</b></dt> 
<dd>Sets the initial speed to X, a real number between 0.001 and 1000.0.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Shows a short explanation of parameters.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>termrec</b>(1), <b>termcat</b>(1), <b>termtime</b>(1).</p>
