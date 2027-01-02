---
title: "midicsv(1)"
name: "midicsv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midicsv/"
description: "midicsv – translate MIDI file to CSV"
---

<p>midicsv – translate MIDI file to CSV</p> <h2>SYNOPSIS</h2>
<pre><code>midicsv [ -u -v ] [ infile [ outfile ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>midicsv</b> reads a standard MIDI file and decodes it into a CSV (Comma-Separated Value) file which preserves all the information in the MIDI file. The ASCII CSV file may be loaded into a spreadsheet or database application, or processed by a program to transform the MIDI data (for example, to key transpose a composition or extract a track from a multi-track sequence). A CSV file in the format created by <b>midicsv</b> may be converted back into a standard MIDI file with the <b>csvmidi</b> program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>Print how-to-call information.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose debugging information on standard error. The MIDI file header is dumped, along with the length of each track in the file.</dd>
</dl> <h2>FILES</h2>
<p>If no <i>infile</i> is specified or <i>infile</i> is ``<b>-</b>'', <b>midicsv</b> reads its input from standard input; if no <i>outfile</i> is given or <i>outfile</i> is ``<b>-</b>'', CSV output is written to standard output. The input and output are processed in a strictly serial manner; consequently <b>midicsv</b> may be used in pipelines without restrictions.</p> <h2>BUGS</h2>
<p><b>midicsv</b> assumes its input is a well-formed standard MIDI file; while some error checking is performed, gross errors in the input file may cause <b>midicsv</b> to crash.</p>
<p>Please report problems to <b>bugs@fourmilab.ch</b>.</p> <h2>SEE ALSO</h2>
<p><b>csvmidi</b>(1), <b>midicsv</b>(5)</p> <h2>AUTHOR</h2><p>John Walker <br/> http://www.fourmilab.ch/ <br/>
</p>
<p>This software is in the public domain. Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided ``as is'' without express or implied warranty.</p>
