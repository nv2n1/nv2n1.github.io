---
title: "gbs2gb(1)"
name: "gbs2gb"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbs2gb/"
description: "gbs2gb – convert module dumps from GBS to GB format"
---

<p>gbs2gb – convert module dumps from GBS to GB format</p> <h2>SYNOPSIS</h2>
<pre><code>gbs2gb [OPTION]... [--] GBS-FILE OUT-FILE</code></pre><h2>DESCRIPTION</h2>
<p>gbs2gb converts a Gameboy module dump in .GBS format to .GB format.</p>
<p>This is a developer tool to make .GBS files playable on real hardware.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of options. The next argument will be treated as GBS-FILE, even when starting with a <b>-</b>.</dd> 
<dt><b>-t</b><i> rom-template</i></dt> 
<dd>Read the rom template from file <i>rom-template</i>. Default is to use the boot rom of the <i>GBS-FILE</i> if available. The conversion will fail if neither <i>rom-template</i> nor <i>GBS-FILE</i> can provide a rom template.</dd> 
<dt><i>GBS-FILE</i></dt> 
<dd>The sound file to read. Must be in uncompressed .GBS format.</dd> 
<dt><i>OUT-FILE</i></dt> 
<dd>The converted file to write. Will be in .GB format. An existing file will be overwritten.</dd>
</dl> <h2>BUGS</h2>
<p>If you encounter bugs, please report them via <i>https://github.com/mmitch/gbsplay/issues</i></p> <h2>AUTHORS</h2>
<p>gbs2gb was written by Tobias Diedrich &lt;<i>ranma+gbsplay@tdiedrich.de</i>&gt; (with contributions from others, see README.md).</p> <h2>COPYRIGHT</h2>
<p>gbs2gb is licensed under GNU GPL v1 or, at your option, any later version.</p> <h2>SEE ALSO</h2>
<p><b>gbsplay</b>(1)</p>
