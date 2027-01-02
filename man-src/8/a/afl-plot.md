---
title: "afl-plot(8)"
name: "afl-plot"
section: "8"
letter: "a"
url: "/docs/linux/man/8-afl-plot/"
description: "afl-plot"
---

<p><b>afl-plot</b></p>
 <h2>SYNOPSIS</h2>
<pre><code>afl-plot [ -g | --graphical ] afl_state_dir graph_output_dir</code></pre><h2>OPTIONS</h2>
<pre>This program generates gnuplot images from afl-fuzz output data.
Usage:
    afl_state_dir       should point to an existing state directory for any
                        active or stopped instance of afl-fuzz
    graph_output_dir    should point to an empty directory where this
                        tool can write the resulting plots to
    -g, --graphical     (optional) display the plots in a graphical window
                        (you should have built afl-plot-ui to use this option)
The program will put index.html and three PNG images in the output directory;
you should be able to view it with any web browser of your choice.
</pre> <h2>AUTHOR</h2>
<p>AFL++ was written by Michal &quot;lcamtuf&quot; Zalewski and is maintained by Marc &quot;van Hauser&quot; Heuse &lt;mh@mh-sec.de&gt;, Dominik Maier &lt;domenukk@gmail.com&gt;, Andrea Fioraldi &lt;andreafioraldi@gmail.com&gt; and Heiko &quot;hexcoder-&quot; Eissfeldt &lt;heiko.eissfeldt@hexco.de&gt; The homepage of AFL++ is: https://github.com/AFLplusplus/AFLplusplus</p>
 <h2>LICENSE</h2>
<p>Apache License Version 2.0, January 2004</p>
