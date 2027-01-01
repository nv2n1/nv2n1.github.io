---
title: "gt-splitfasta(1)"
name: "gt-splitfasta"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-splitfasta/"
description: "gt-splitfasta – Split the supplied fasta file."
---

<p>gt-splitfasta – Split the supplied fasta file.</p> <h2>SYNOPSIS</h2>
<pre><code>gt splitfasta [option ...] fastafile</code></pre><h2>DESCRIPTION</h2>
<p><b>-numfiles</b> [<i>value</i>]</p>
<p>set the number of target files (default: 0)</p>
<p><b>-targetsize</b> [<i>value</i>]</p>
<p>set the target file size in MB (default: 50)</p>
<p><b>-splitdesc</b> [<i>string</i>]</p>
<p>put every fasta entry in a separate file named by its description in the given directory (default: undefined)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
