---
title: "gbsinfo(1)"
name: "gbsinfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbsinfo/"
description: "gbsinfo – display Gameboy sound file information"
---

<p>gbsinfo – display Gameboy sound file information</p> <h2>SYNOPSIS</h2>
<pre><code>gbsinfo [OPTION]... [--] GBS-FILE</code></pre><h2>DESCRIPTION</h2>
<p>gbsinfo displays information about a Gameboy module dump (.GBS format).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of options. The next argument will be treated as GBS-FILE, even when starting with a <b>-</b>.</dd> 
<dt><i>GBS-FILE</i></dt> 
<dd>The sound file to read. Must be in uncompressed .GBS format.</dd>
</dl> <h2>BUGS</h2>
<p>If you encounter bugs, please report them via <i>https://github.com/mmitch/gbsplay/issues</i></p> <h2>AUTHORS</h2>
<p>gbsinfo was written by Tobias Diedrich &lt;<i>ranma+gbsplay@tdiedrich.de</i>&gt; (with contributions from others, see README.md).</p> <h2>COPYRIGHT</h2>
<p>gbsinfo is licensed under GNU GPL v1 or, at your option, any later version.</p> <h2>SEE ALSO</h2>
<p><b>gbsplay</b>(1)</p>
