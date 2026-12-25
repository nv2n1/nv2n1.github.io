---

title: "ms_print(1)"
name: "ms_print"
section: "1"
letter: "m"
url: "/docs/linux/man/1-ms_print/"
description: "ms_print – post-processing tool for Massif"
---

<p>ms_print – post-processing tool for Massif</p> <h2>SYNOPSIS</h2>
<pre><code>ms_print [options] massif-out-file</code></pre><h2>DESCRIPTION</h2>
<p><b>ms_print</b> takes an output file produced by the Valgrind tool Massif and prints the information in an easy-to-read form.</p> <h2>OPTIONS</h2>
<p><b>-h --help </b></p>
<p>Show the help message.</p>
<p><b>--version </b></p>
<p>Show the version number.</p>
<p><b>--threshold=&lt;m.n&gt; [default: 1.0] </b></p>
<p>Same as Massif's <b>--threshold</b> option, but applied after profiling rather than during.</p>
<p><b>--x=&lt;4..1000&gt; [default: 72]</b></p>
<p>Width of the graph, in columns.</p>
<p><b>--y=&lt;4..1000&gt; [default: 20] </b></p>
<p>Height of the graph, in rows.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Nicholas Nethercote.</p>
