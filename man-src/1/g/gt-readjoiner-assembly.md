---
title: "gt-readjoiner-assembly(1)"
name: "gt-readjoiner-assembly"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-readjoiner-assembly/"
description: "gt-readjoiner-assembly – Construct string graph and output contigs."
---

<p>gt-readjoiner-assembly – Construct string graph and output contigs.</p> <h2>SYNOPSIS</h2>
<pre><code>gt readjoiner assembly [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-readset</b> [<i>string</i>]</p>
<p>specify the readset name (default: undefined)</p>
<p><b>-spmfiles</b> [<i>value</i>]</p>
<p>number of SPM files to read this must be equal to the value of -j for the overlap phase (default: 1)</p>
<p><b>-l</b> [<i>value</i>]</p>
<p>specify the minimum SPM length (default: 0)</p>
<p><b>-depthcutoff</b> [<i>value</i>]</p>
<p>specify the minimal number of nodes in a contig (default: 3)</p>
<p><b>-lengthcutoff</b> [<i>value</i>]</p>
<p>specify the minimal length of a contig (default: 100)</p>
<p><b>-errors</b> [<i>yes|no</i>]</p>
<p>search graph features which may originate from sequencing errors and remove them (default: no)</p>
<p><b>-bubble</b> [<i>value</i>]</p>
<p>number of rounds of p-bubble removal to perform (default: 3)</p>
<p><b>-deadend</b> [<i>value</i>]</p>
<p>number of rounds of dead end removal to perform a dead end (default: 10)</p>
<p><b>-deadend-depth</b> [<i>value</i>]</p>
<p>specify the maximal depth of a path to an end-vertex by which the path shall be considered a dead end (default: 10)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-q</b> [<i>yes|no</i>]</p>
<p>suppress standard output messages (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
