---
title: "halstreamer(1)"
name: "halstreamer"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halstreamer/"
description: "halstreamer – stream file data into HAL in real-time"
---

<p>halstreamer – stream file data into HAL in real-time</p> <h2>SYNOPSIS</h2>
<pre><code>halstreamer [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>streamer</b>(9) and <b>halstreamer</b> are used together to stream data from a file into the HAL in real-time. <b>streamer</b> is a real-time HAL component that exports HAL pins and creates a FIFO in shared memory. <b>hal_streamer</b> is a non-realtime program that copies data from stdin into the FIFO, so that <b>streamer</b> can write it to the HAL pins.</p> <h2>OPTIONS</h2>
<p><b>-c</b> <i>CHAN</i></p>
<p>Instructs <b>halstreamer</b> to write to FIFO <i>CHAN</i>. FIFOs are numbered from zero, and the default value is zero, so this option is not needed unless multiple FIFOs have been created.</p>
<p><i>FILENAME</i></p>
<p>Instructs <b>halsampler</b> to read from <i>FILENAME</i> instead of from stdin.</p> <h2>USAGE</h2>
<p>A FIFO must first be created by loading <b>streamer</b>(9) with <b>halcmd loadrt</b> or a <b>loadrt</b> command in a HAL file. Then <b>halstreamer</b> can be invoked to begin writing data into the FIFO.</p>
<p>Data is read from stdin, and is almost always either redirected from a file or piped from some other program, since keyboard input would be unable to keep up with even slow streaming rates.</p>
<p>Each line of input must match the pins that are attached to the FIFO, for example, if the <b>streamer</b> config string was &quot;ffbs&quot; then each line of input must consist of two floats, a bit, and a signed integer, in that order and separated by whitespace. Floats must be formatted as required by <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), signed and unsigned integers must be formatted as required by <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3) and <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3), and bits must be either <i>0</i> or <i>1</i>.</p>
<p>Input lines that begin with <i>#</i> will be treated as comments and silently skipped.</p>
<p><b>halstreamer</b> transfers data to the FIFO as fast as possible until the FIFO is full, then it retries at regular intervals, until it is either killed or reads EOF from stdin. Data can be redirected from a file or piped from some other program.</p>
<p>The FIFO size should be chosen to ride through any momentary disruptions in the flow of data, such as disk seeks. If the FIFO is big enough, <b>halstreamer</b> can be restarted with the same or a new file before the FIFO empties, resulting in a continuous stream of data.</p>
<p>The data format for <b>halstreamer</b> input is the same as for <b>halsampler</b>(1) output, so <i>waveforms</i> captured with <b>halsampler</b> can be replayed using <b>halstreamer</b>.</p> <h2>EXIT STATUS</h2>
<p>If a problem is encountered during initialization, <b>halstreamer</b> prints a message to stderr and returns failure.</p>
<p>If a badly formatted line is encountered while writing to the FIFO, it prints a message to stderr, skips the line, and continues (this behavior may be revised in the future).</p>
<p>Upon reading EOF from the input, it returns success. If it is terminated before the input ends, it returns failure.</p> <h2>SEE ALSO</h2>
<p><b>streamer</b>(9) <b>sampler</b>(9) <b>halsampler</b>(1)</p> <h2>AUTHOR</h2>
<p>Original version by John Kasunich, as part of the LinuxCNC project. Improvements by several other members of the LinuxCNC development team.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to jmkasunich AT users DOT sourceforge DOT net</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 John Kasunich. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
