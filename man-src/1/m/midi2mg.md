---
title: "midi2mg(1)"
name: "midi2mg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midi2mg/"
description: "midi2mg – convert a midi file into midge(1) text format."
---

<p>midi2mg – convert a midi file into midge(1) text format.</p>
 <h2>SYNOPSIS</h2>
<pre><code>midi2mg [ options ] midi_file</code></pre><h2>DESCRIPTION</h2>
<p><b>midi2mg</b> reads a midi file and writes its contents to a file in midge(1) text format. It prints a message to stdout for any midi events it can't handle.</p>
 <h2>OPTIONS</h2>
<p><b>-h</b> or <b>--help</b></p>
<dl> 
 
<dd>Display help text.</dd>
</dl>
<p><b>-v</b> or <b>--verbose</b></p>
<dl> 
 
<dd>Print verbose messages to stdout.</dd>
</dl>
<p><b>-q</b> or <b>--quiet</b></p>
<dl> 
 
<dd>Quiet. No stdout.</dd>
</dl>
<p><b>-o file</b> or <b>--outfile file</b></p>
<dl> 
 
<dd>Write output to <b>file</b>. Otherwise converts file.mid to file.mg Outputs to stdout if <b>file</b> is `<b>-</b>'. When outputting to stdout quiet mode is automatically set unless verbose mode is set earlier on the command line.</dd>
</dl>
<p><b>-w</b> or <b>--ignore-wrong-track</b></p>
<dl> 
 
<dd>Ignore MIDI events on the wrong channel instead of exiting.</dd>
</dl>
<p><b>-n i[,j...]</b> or <b>--include-tracks i[,j...]</b></p>
<dl> 
 
<dd>Only convert the tracks in the comma separated list, with track numbers starting from 1.</dd>
</dl>
<p><b>-N i[,j...]</b> or <b>--exclude-tracks i[,j...]</b></p>
<dl> 
 
<dd>Convert all tracks <b>except</b> those specified in the comma separated list.</dd>
</dl>
<p><b>-t</b> n or <b>--tuplet-factor</b> n</p>
<dl> 
 
<dd>An additional factor for files with odd note lengths, to prevent them being translated as decimals (<b>n</b> should be a prime number greater than 3).</dd>
</dl>
<p><b>-F</b> or <b>--no-factorise</b><b></b></p>
<dl> 
 
<dd>Do not factorise time values (may help to decipher unusual tuplet values).  </dd>
</dl> <h2>BUGS</h2>
<p>Does not correctly handle some text events.</p>
<p>Does not handle SMTPE style tempo events.</p>
<p>Does not handle changes of tempo/time_sig/key if these are on a separate tempo track.</p>
 <h2>SEE ALSO</h2>
<p>midge(1)</p>
 <h2>AUTHOR</h2>
<p>David Riley &lt;dave@dmriley.demon.co.uk&gt;</p>
