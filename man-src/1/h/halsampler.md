---
title: "halsampler(1)"
name: "halsampler"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halsampler/"
description: "halsampler – sample data from HAL in realtime"
---

<p>halsampler – sample data from HAL in realtime</p> <h2>SYNOPSIS</h2>
<pre><code>halsampler [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sampler</b>(9) and <b>halsampler</b> are used together to sample HAL data in real time and store it in a file. <b>sampler</b> is a realtime HAL component that exports HAL pins and creates a FIFO in shared memory. It then begins sampling data from the HAL and storing it to the FIFO. <b>halsampler</b> is a non-realtime program that copies data from the FIFO to stdout, where it can be redirected to a file or piped to some other program.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>CHAN</i></dt> 
<dd>instructs <b>halsampler</b> to read from FIFO <i>CHAN</i>. FIFOs are numbered from zero, and the default value is zero, so this option is not needed unless multiple FIFOs have been created.</dd> 
<dt><b>-n </b><i>COUNT</i></dt> 
<dd>instructs <b>halsampler</b> to read <i>COUNT</i> samples from the FIFO, then exit. If <b>-n</b> is not specified, <b>halsampler</b> will read continuously until it is killed.</dd> 
<dt><b>-t</b></dt> 
<dd>instructs <b>halsampler</b> to tag each line by printing the sample number in the first column.</dd> 
<dt><b>FILENAME</b></dt> 
<dd>instructs <b>halsampler</b> to write to <b>FILENAME</b> instead of to stdout.</dd>
</dl> <h2>USAGE</h2>
<p>A FIFO must first be created by loading <b>sampler</b>(9) with <b>halcmd loadrt</b> or a <b>loadrt</b> command in a HAL file. Then <b>halsampler</b> can be invoked to begin printing data from the FIFO to stdout.</p>
<p>Data is printed one line per sample. If <b>-t</b> was specified, the sample number is printed first. The data follows, in the order that the pins were defined in the config string. For example, if the <b>sampler</b> config string was &quot;ffbs&quot; then a typical line of output (without <b>-t</b>) would look like:</p>
<p>123.55 33.4 0 -12</p>
<p><b>halsampler</b> prints data as fast as possible until the FIFO is empty, then it retries at regular intervals, until it is either killed or has printed <i>COUNT</i> samples as requested by <b>-n</b>. Usually, but not always, data printed by <b>halsampler</b> will be redirected to a file or piped to some other program.</p>
<p>The FIFO size should be chosen to absorb samples captured during any momentary disruptions in the flow of data, such as disk seeks, terminal scrolling, or the processing limitations of subsequent program in a pipeline. If the FIFO gets full and <b>sampler</b> is forced to overwrite old data, <b>halsampler</b> will print 'overrun' on a line by itself to mark each gap in the sampled data. If <b>-t</b> was specified, gaps in the sequential sample numbers in the first column can be used to determine exactly how many samples were lost.</p>
<p>The data format for <b>halsampler</b> output is the same as for <b>halstreamer</b>(1) input, so 'waveforms' captured with <b>halsampler</b> can be replayed using <b>halstreamer</b>. The <b>-t</b> option should not be used in this case.</p>
 <h2>EXIT STATUS</h2>
<p>If a problem is encountered during initialization, <b>halsampler</b> prints a message to stderr and returns failure.</p>
<p>Upon printing <i>COUNT</i> samples (if <b>-n</b> was specified) it will shut down and return success. If it is terminated before printing the specified number of samples, it returns failure. This means that when <b>-n</b> is not specified, it will always return failure when terminated.</p>
 <h2>SEE ALSO</h2>
<p><b>sampler</b>(9) <b>streamer</b>(9) <b>halstreamer</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Original version by John Kasunich, as part of the LinuxCNC project. Improvements by several other members of the LinuxCNC development team.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006 John Kasunich. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
