---
title: "gt-sequniq(1)"
name: "gt-sequniq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-sequniq/"
description: "gt-sequniq – Filter out repeated sequences in given sequence files."
---

<p>gt-sequniq – Filter out repeated sequences in given sequence files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt sequniq [option ...] sequence_file [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-rev</b> [<i>yes|no</i>]</p>
<p>also filter out sequences whose reverse complement is identical to a sequence already output (default: no)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>The tool will only remove identical duplicates of sequences, not substrings contained within other sequences.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
