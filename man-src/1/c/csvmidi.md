---
title: "csvmidi(1)"
name: "csvmidi"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvmidi/"
description: "csvmidi – encode CSV file as MIDI"
---

<p>csvmidi – encode CSV file as MIDI</p> <h2>SYNOPSIS</h2>
<pre><code>csvmidi [ -u -v -x -z ] [ infile [ outfile ] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>csvmidi</b> reads a CSV (Comma-Separated Value) file in the format written by <b>midicsv</b> and creates the equivalent standard MIDI file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u</b></dt> 
<dd>Print how-to-call information.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose debugging information on standard error. The MIDI file header is dumped, along with the length of each track in the file.</dd> 
<dt><b>-x</b></dt> 
<dd>MIDI streams support a rudimentary form of compression in which successive events with the same ``status'' (event type and channel) may omit the status byte. By default <b>csvmidi</b> avails itself of this compression. If the <b>-x</b> option is specified, the status byte is emitted for all events-it is never compressed even when the MIDI standard permits it to be.</dd> 
<dt><b>-z</b></dt> 
<dd>Most errors detected in CSV records cause a warning message to be displayed on standard error and the record ignored. The <b>-z</b> option causes <b>csvmidi</b> to immediately terminate processing when the first error is detected.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If no errors or warnings are detected <b>csvmidi</b> exits with status 0. A status of of 1 is returned if one or more errors were detected in the CSV input file, while a status of 2 indicates a syntax error on the command line or inability to open the input or output file.</p> <h2>FILES</h2>
<p>If no <i>infile</i> is specified or <i>infile</i> is ``<b>-</b>'', <b>csvmidi</b> reads its input from standard input; if no <i>outfile</i> is given or <i>outfile</i> is ``<b>-</b>'', MIDI output is written to standard output. The input and output are processed in a strictly serial manner; consequently <b>csvmidi</b> may be used in pipelines without restrictions.</p> <h2>BUGS</h2>
<p><b>csvmidi</b> assumes its input is in the format written by <b>midicsv</b>. If supplied a CSV file with well-formed records which nonetheless makes no semantic sense as a MIDI file, the results will, in all likelihood, simply perplex any program or instrument to which it's sent. <b>csvmidi</b> checks for missing fields and range checks all numeric values, but does not perform higher-level consistency checking (for example, making sure that every note on event is paired with a subsequent note off). That level of verification, if required, should be done on the CSV file before it is processed by <b>csvmidi</b>.</p>
<p>Exporting a file to CSV with <b>midicsv</b> and then importing it with <b>csvmidi</b> is not guaranteed to create an identical MIDI file. MIDI files support compression modes which are not obligatory. A MIDI file exported to CSV and then re-imported should, however, be <i>equivalent</i> to the original file and should, if exported to CSV, be identical to the CSV exported from the original file.</p>
<p>Please report problems to <b>bugs@fourmilab.ch</b>.</p> <h2>SEE ALSO</h2>
<p><b>midicsv</b>(1), <b>midicsv</b>(5)</p> <h2>AUTHOR</h2><p>John Walker <br/> http://www.fourmilab.ch/ <br/>
</p>
<p>This software is in the public domain. Permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, without any conditions or restrictions. This software is provided ``as is'' without express or implied warranty.</p>
