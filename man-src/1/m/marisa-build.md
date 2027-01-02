---
title: "marisa-build(1)"
name: "marisa-build"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marisa-build/"
description: "marisa-build – A tool to build a dictionary from a set of key"
---

<p>marisa-build – A tool to build a dictionary from a set of key</p> <h2>SYNOPSIS</h2>
<pre><code>marisa-build [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>marisa-build</b> is a tool to build a dictionary from a set of keys. This tool takes as input newline-delimited keys and writes the dictionary to the standard output.</p>
<p>Users can specify parameters through command line options. See <b>marisa-build -h</b> for the list of options.</p>
<p>If an input line contains horizontal tabs, the last one serves as the delimiter between a key and its weight which is used to optimize the order of nodes. Estimated frequency of each key, given as the weight, may improve the search performance.</p> <h2>SEE ALSO</h2>
<p>The programs are generated from /usr/share/doc/libmarisa-dev/readme.en.html in <b>libmarisa-dev</b> package.</p>
