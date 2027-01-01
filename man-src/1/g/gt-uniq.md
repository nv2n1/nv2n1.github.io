---
title: "gt-uniq(1)"
name: "gt-uniq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-uniq/"
description: "gt-uniq – Filter out repeated feature node graphs in a sorted GFF3 file."
---

<p>gt-uniq – Filter out repeated feature node graphs in a sorted GFF3 file.</p> <h2>SYNOPSIS</h2>
<pre><code>gt uniq [option ...] [GFF3_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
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
<p>A depth-first traversal of a feature node graph starts at the top-level feature node (or pseudo-node) and explores as far along each branch as possible before backtracking. Let’s assume that the feature nodes are stored in a list in the order of their traversal (called the “feature node list”).</p>
<p>Two feature node graphs are considered to be repeated if their feature node list (from the depth-first traversal) have the same length and each feature node pair (from both lists at the same position) is “similar”.</p>
<p>Two feature nodes are “similar”, if they have the same sequence ID, feature type, range, strand, and phase.</p>
<p>For such a repeated feature node graph the one with the higher score (of the top-level feature) is kept. If only one of the feature node graphs has a defined score, this one is kept.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
