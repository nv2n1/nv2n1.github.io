---
title: "marisa-benchmark(1)"
name: "marisa-benchmark"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marisa-benchmark/"
description: "marisa-benchmark – A tool to benchmark libmarisa"
---

<p>marisa-benchmark – A tool to benchmark libmarisa</p> <h2>SYNOPSIS</h2>
<pre><code>marisa-benchmark [options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>marisa-benchmark</b> is a tool to benchmark libmarisa. This tool takes the same input as marisa-build and measures the performance of libmarisa for the given set of keys. This tool is useful to fix dictionary settings.</p>
<p>For the search performance, marisa-benchmark measures the time to lookup or search keys in input order. When the keys are given in lexicographic order, few cache misses will occur in the benchmark. In contrast, when the keys are given in random order, many cache misses will occur in the benchmark.</p>
<p>See <b>marisa-benchmark -h</b> for the list of options.</p> <h2>SEE ALSO</h2>
<p>The programs are generated from /usr/share/doc/libmarisa-dev/readme.en.html in <b>libmarisa-dev</b> package.</p>
