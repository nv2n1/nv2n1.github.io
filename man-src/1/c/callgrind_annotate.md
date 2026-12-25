---

title: "callgrind_annotate(1)"
name: "callgrind_annotate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-callgrind_annotate/"
description: "callgrind_annotate – post-processing tool for the Callgrind"
---

<p>callgrind_annotate – post-processing tool for the Callgrind</p> <h2>SYNOPSIS</h2>
<pre><code>callgrind_annotate [options]
    [callgrind-out-file [source-files...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>callgrind_annotate</b> takes an output file produced by the Valgrind tool Callgrind and prints the information in an easy-to-read form.</p> <h2>OPTIONS</h2>
<p><b>-h --help</b></p>
<p>Show summary of options.</p>
<p><b>--version</b></p>
<p>Show version of callgrind_annotate.</p>
<p><b>--show=A,B,C [default: all]</b></p>
<p>Only show figures for events A,B,C.</p>
<p><b>--threshold=&lt;0--100&gt; [default: 99%] </b></p>
<p>Percentage of counts (of primary sort event) we are interested in.</p><p>callgrind_annotate stops printing functions when the sum of the cost percentage of the printed functions is bigger or equal to the given threshold percentage.</p> <p><b>--sort=A,B,C</b></p>
<p>Sort columns by events A,B,C [event column order].</p><p>Optionally, each event is followed by a : and a threshold, to specify different thresholds depending on the event.</p>
<p>callgrind_annotate stops printing functions when the sum of the cost percentage of the printed functions for all the events is bigger or equal to the given event threshold percentages.</p>
<p>When one or more thresholds are given via this option, the value of <b>--threshold</b> is ignored.</p> <p><b>--show-percs=&lt;no|yes&gt; [default: no] </b></p>
<p>When enabled, a percentage is printed next to all event counts. This helps gauge the relative importance of each function and line.</p>
<p><b>--auto=&lt;yes|no&gt; [default: yes] </b></p>
<p>Annotate all source files containing functions that helped reach the event count threshold.</p>
<p><b>--context=N [default: 8] </b></p>
<p>Print N lines of context before and after annotated lines.</p>
<p><b>--inclusive=&lt;yes|no&gt; [default: no] </b></p>
<p>Add subroutine costs to functions calls.</p>
<p><b>--tree=&lt;none|caller|calling|both&gt; [default: none] </b></p>
<p>Print for each function their callers, the called functions or both.</p>
<p><b>-I, --include=&lt;dir&gt; </b></p>
<p>Add <b>dir</b> to the list of directories to search for source files.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Josef Weidendorfer &lt;Josef.Weidendorfer@gmx.de&gt;.</p>
<p>This manual page was written by Philipp Frauenfelder &lt;pfrauenf@debian.org&gt;.</p>
