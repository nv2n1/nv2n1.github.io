---

title: "btparser(1)"
name: "btparser"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btparser/"
description: "btparser – a backtrace analyzer"
---

<p> btparser &#8211; a backtrace analyzer</p>
<h2>SYNOPSIS</h2>
<p> <code>btparser</code> [option]&#8230; [FILE]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> <i>btparser</i> is a command line tool that analyzes backtraces produced by GDB and provides their textual representation useful for crash duplication detection. </p>
<p> By default, btparser prints the backtrace tree created by parsing the input file. </p>
<h2>OPTIONS</h2>
<p> <code>Basic startup options</code></p>
<dl>
<dt>-V, --version</dt>
<dd> Displays version of btparser.</dd>
<dt>-?, --help</dt>
<dd> Print a help message describing all of btparser's command-line options. </dd>
</dl>
<p> <code>Actions</code></p>
<dl>
<dt>-r, --rate</dt>
<dd> Print a float number between 0 and 1, representing the quality of the backtrace.</dd>
<dt>-c, --crash-function</dt>
<dd> Print the name of the function where the program crashed, if it&#8217;s successfully detected.</dd>
<dt>-h, --duplicate-hash</dt>
<dd> Print a short, textual representation of the backtrace, useful for detecting the backtrace duplicates.</dd>
<dt>-s, --distances</dt>
<dd> Print Damerau–Levenshtein distances between the backtraces specified on the command line.</dd>
<dt>-g, --dendrogram</dt>
<dd> Cluster backtraces by their distance and print an ASCII representation of the dendrogram.</dd>
<dt>-l, --clusters=LEVEL</dt>
<dd> Print clusters cut from the dendrogram at the specified level. </dd>
</dl>
<p> <code>Additional options</code></p>
<dl>
<dt>-i, --stdin</dt>
<dd> Read input from the standard input rather than file.</dd>
<dt>-m, --max-frames=FRAMES</dt>
<dd> When creating optimized backtrace or preparing backtrace for comparison, limit the number of frames to FRAMES. (default 8)</dd>
<dt>-z, --min-cluster-size=SIZE</dt>
<dd> When printing clusters, ignore clusters that contain fewer than SIZE objects. (default 2)</dd>
<dt>-d, --debug</dt>
<dd> Prints debug information when scanning/parsing the backtrace.</dd>
<dt>-v, --verbose</dt>
<dd> Print more output than usual. </dd>
</dl>
