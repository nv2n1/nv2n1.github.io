---
title: "repobench(1)"
name: "repobench"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repobench/"
description: "repobench – generate and/or display reposurgeon benchmarks"
---

<p>repobench – generate and/or display reposurgeon benchmarks</p> <h2>SYNOPSIS</h2>
<pre><code>repobench [-h] [-c cmd] [-p datafiles] [-o datafiles] [-s runtime|heap|highwater] [dumpfile min step max]</code></pre><h2>OPTIONS</h2>
<p>-c cmd</p>
<p>Pass cmd to reposurgeon before the stream-file read.</p>
<p>-h</p>
<p>Display option help</p>
<p>-p</p>
<p>Call the gnuplot interpreter to generate a graph</p>
<p>-o</p>
<p>Generate a graph in SVG format to stdout</p>
<p>-s style</p>
<p>Set which statistic to display in the graph. The default is runtime.</p> <h2>DESCRIPTION</h2>
<p>This script has two modes; generate or display. They’re separated so that the expensive result from generate mode can be kept around for repeated visualization.</p> <h3>GENERATE MODE</h3>
<p>In generate mode (the default) it runs reposurgeon multiple times with different readlimit values and writes out performance statistics for each run to a datafile. The name of that datafile is reported.</p>
<p>In display (-p) mode, a benchmark-data file is sent to gnuplot to make a graph. An alternate display mode (with -o) ships the graph to standard output as an SVG.</p>
<p>Generate mode takes four arguments, the dump file to read followed by the minimum, step, and maximum values to use for readlimit. The dump file may be specified as a path relative to the current directory. This leaves the following files in the current directory:</p>

<p>•A logfile for each conversion run. Extension .log.</p>

<p>•A <b>single</b> data file with lines correlating elapsed time to two measures of memory. One entry per run in the readlimit loop. Extension .dat.</p>
<p>The data will be recorded in a file named after the current git revision, as an aid to comparing multiple historical revisions of the code.</p>
<p>New data is simply appended to the end of the data file, so it is useful to run this script multiple times with different step values. For example, the GCC repository had ~280k revisions. Running this first with a step of 50k to see a rough graph in a shorter amount of time, followed by runs with smaller step values, such as 10k or 1k, is recommended.</p>
<p>Generate mode uses sudo to instruct the kernel to drop everything from the file system cache between runs.</p>
<p>To change the behavior of reposurgeon you can user the -c option to pass it a command-line argument.</p> <h3>DISPLAY MODE</h3>
<p>Display mode with a single file argument takes a previously generated datafile and renders it as a graph. Curve fitting is attempted. Use the -p option for interactive gnuplot, or the -o option to ship an SVG to stdout. The -s option can be used to choose which statistic to graph.</p>
<p>Giving multiple files with display mode suppresses curve fitting and produces a comparative graph. The -o, -p, and -s options are interpreted. This mode is useful in checking for performance regressions.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-reposurgeon/">reposurgeon</a>(1).</p> <h2>AUTHOR</h2>
<p>Daniel Brooks, Eric S. Raymond. This tool is distributed with reposurgeon; see the <i>project</i> &lt;http://www.catb.org/~esr/reposurgeon&gt; page&quot; .</p>
