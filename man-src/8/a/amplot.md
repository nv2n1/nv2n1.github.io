---
title: "amplot(8)"
name: "amplot"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amplot/"
description: "amplot – visualize the behavior of Amanda"
---

<p>amplot – visualize the behavior of Amanda</p> <h2>SYNOPSIS</h2>
<pre><code>amplot [-b] [-c] [-e] [-g] [-l] [-p] [-t T] amdump_files</code></pre><h2>DESCRIPTION</h2>
<p><b>Amplot</b> reads an <b>amdump</b> output file that Amanda generates each run (e.g. <i>amdump.1</i>) and translates the information into a picture format that may be used to determine how your installation is doing and if any parameters need to be changed. <b>Amplot</b> also prints out <b>amdump</b> lines that it either does not understand or knows to be warning or error lines and a summary of the start, end and total time for each backup image.</p>
<p><b>Amplot</b> is a shell script that executes an <b>awk</b> program (<i>amplot.awk</i>) to scan the <b>amdump</b> output file. It then executes a <b>gnuplot</b> program (<i>amplot.g</i>) to generate the graph. The <b>awk</b> program is written in an enhanced version of awk, such as GNU awk (<b><a href="/docs/linux/man/1-gawk/">gawk</a></b>(1) version 2.15 or later) or <b><a href="/docs/linux/man/1-nawk/">nawk</a></b>(1).</p>
<p>During execution, <b>amplot</b> generates a few temporary files that <b>gnuplot</b> uses. These files are deleted at the end of execution.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Generate b/w postscript file (need <b>-p</b>).</p>
<p><b>-c</b></p>
<p>Compress <i>amdump_files</i> after plotting.</p>
<p><b>-e</b></p>
<p>Extend the X (time) axis if needed.</p>
<p><b>-g</b></p>
<p>Direct <i>gnuplot</i> output directly to the X11 display (default).</p>
<p><b>-p</b></p>
<p>Direct postscript output to file <i>YYYYMMDD</i><i>.ps</i> (opposite of <b>-g</b>).</p>
<p><b>-l</b></p>
<p>Generate landscape oriented output (needs <b>-p</b>).</p>
<p><b>-t </b><i>T</i></p>
<p>Set the right edge of the plot to be <i>T</i> hours.</p>
<p>The <i>amdump_files</i> may be in various compressed formats (<i>compress</i>, <b>gzip</b>, <b>pact</b>, <b>compact</b>).</p> <h2>INTERPRETATION</h2>
<p>The figure is divided into a number of regions. There are titles on the top that show important statistical information about the configuration and from this execution of <b>amdump</b>. In the figure, the X axis is time, with 0 being the moment <b>amdump</b> was started. The Y axis is divided into 5 regions:</p>
<p><i>QUEUES:</i> How many backups have not been started, how many are waiting on space in the holding disk and how many have been transferred successfully to tape.</p>
<p><i>%BANDWIDTH:</i> Percentage of allowed network bandwidth in use.</p>
<p><i>HOLDING DISK:</i> The higher line depicts space allocated on the holding disk to backups in progress and completed backups waiting to be written to tape. The lower line depicts the fraction of the holding disk containing completed backups waiting to be written to tape including the file currently being written to tape. The scale is percentage of the holding disk.</p>
<p><i>TAPE:</i> Tape drive usage.</p>
<p><i>%DUMPERS:</i> Percentage of active dumpers.</p>
<p>The idle period at the left of the graph is time <b>amdump</b> is asking the machines how much data they are going to dump. This process can take a while if hosts are down or it takes them a long time to generate estimates.</p> <h2>BUGS</h2>
<p>Reports lines it does not recognize, mainly error cases but some are legitimate lines the program needs to be taught about.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amdump/">amdump</a></b>(8), <b><a href="/docs/linux/man/1-gnuplot/">gnuplot</a></b>(1), <b><a href="/docs/linux/man/1-compress/">compress</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Olafur Gudmundsson</b> &lt;ogud@tis.com&gt;</p>
<p>Trusted Information Systems</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
