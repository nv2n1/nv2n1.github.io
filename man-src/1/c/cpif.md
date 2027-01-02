---
title: "cpif(1)"
name: "cpif"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpif/"
description: "cpif – selectively update files"
---

<p>cpif – selectively update files</p> <h2>SYNOPSIS</h2>
<pre><code>cpif [-eq|-ne] file ...</code></pre><h2>DESCRIPTION</h2>
<p><i>cpif</i> is an auxiliary tool for use with <i>notangle</i>(1) and <i><a href="/docs/linux/man/1-make/">make</a></i>(1). <i>cpif</i> compares its standard input to each of the named files, overwriting the file if the comparison succeeds or if the named file does not exist. If neither <b>-eq</b> or <b>-ne</b> is specified, the default is <b>-ne</b>. Typical usage is in the following default rule, suitable for use in a Makefile. <br/> .nw.h: ; notangle -Rheader $*.nw | cpif $*.h</p> <h2>SEE ALSO</h2>
<p><i>notangle</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
