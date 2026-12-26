---

title: "fio_generate_plots(1)"
name: "fio_generate_plots"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fio_generate_plots/"
description: "fio_generate_plots – Generate plots for Flexible I/O Tester"
---

<p>fio_generate_plots – Generate plots for Flexible I/O Tester</p> <h2>SYNOPSIS</h2>
<pre><code>fio_generate_plots title</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>fio_generate_plots</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>fio_generate_plots</b> is a shell script that uses gnuplot to generate plots from fio run with --latency-log (-l) and/or --bandwidth-log (-w). It expects the log files that fio generated in the current directory.</p> <h2>OPTIONS</h2>
<p>The script takes the title of the plot as only argument. It does not offer any additional options.</p> <h2>AUTHOR</h2>
<p>fio_generate_plots was written by Jens Axboe &lt;axboe@kernel.dk&gt;</p>
<p>This manual page was written by Martin Steigerwald &lt;ms@teamix.de&gt;, for the Debian project (but may be used by others).</p>
