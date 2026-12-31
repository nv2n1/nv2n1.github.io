---

title: "midi2ly(1)"
name: "midi2ly"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midi2ly/"
description: "midi2ly – manual page for midi2ly (LilyPond) 2.24.4"
---

<p>midi2ly – manual page for midi2ly (LilyPond) 2.24.4</p> <h2>SYNOPSIS</h2>
<pre><code>midi2ly [OPTION]... FILE</code></pre><h2>DESCRIPTION</h2>
<p>Convert MIDI to LilyPond input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--absolute-pitches</b></dt> 
<dd>print absolute pitches</dd> 
<dt><b>-d</b>, <b>--duration-quant</b>=<i>DUR</i></dt> 
<dd>quantise note durations on DUR</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>debug printing</dd> 
<dt><b>-e</b>, <b>--explicit-durations</b></dt> 
<dd>print explicit durations</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help and exit</dd> 
<dt><b>-i</b>, <b>--include-header</b>=<i>FILE</i></dt> 
<dd>prepend FILE to output</dd> 
<dt><b>-k</b>, <b>--key</b>=<i>ALT[</i>:MINOR]</dt> 
<dd>set key: ALT=+sharps|-flats; MINOR=1</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>write output to FILE</dd> 
<dt><b>-p</b>, <b>--preview</b></dt> 
<dd>preview of first 4 bars</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress progress messages and warnings about excess voices</dd> 
<dt><b>-s</b>, <b>--start-quant</b>=<i>DUR</i></dt> 
<dd>quantise note starts on DUR</dd> 
<dt><b>-S</b>, <b>--skip</b></dt> 
<dd>use s instead of r for rests</dd> 
<dt><b>-t</b>, <b>--allow-tuplet</b>=<i>DUR</i>*NUM/DEN</dt> 
<dd>allow tuplet durations DUR*NUM/DEN</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>--version</b></dt> 
<dd>show version number and exit</dd> 
<dt><b>-w</b>, <b>--warranty</b></dt> 
<dd>show warranty and copyright</dd> 
<dt><b>-x</b>, <b>--text-lyrics</b></dt> 
<dd>treat every text as a lyric</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>$ midi2ly --key=-2:1 --duration-quant=32 --allow-tuplet=4*2/3 --allow-tuplet=2*4/3 foo.midi</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs via bug-lilypond@gnu.org</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>midi2ly</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>midi2ly</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info midi2ly</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
