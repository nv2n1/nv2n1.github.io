---
title: "gt-matchtool(1)"
name: "gt-matchtool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-matchtool/"
description: "gt-matchtool – Parse match formats and/or invoke matching tools."
---

<p>gt-matchtool – Parse match formats and/or invoke matching tools.</p> <h2>SYNOPSIS</h2>
<pre><code>gt matchtool [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-type</b> [<i>...</i>]</p>
<p>choose match file format: OPENMATCH: <i>open match</i> format, e.g. vmatch BLASTOUT : tabular BLAST output (-m 8) BLASTALLP: invoke BLASTALL with blastp BLASTALLN: invoke BLASTALL with blastn BLASTP : invoke blastp BLASTN : invoke blastn LAST : invoke LAST SW : use Smith-Waterman (default: OPENMATCH)</p>
<p><b>-matchfile</b> [<i>filename</i>]</p>
<p>set input file name (default: undefined)</p>
<p><b>-db</b> [<i>filename</i>]</p>
<p>set database file name (default: undefined)</p>
<p><b>-swminlen</b> [<i>value</i>]</p>
<p>set minimum required alignment length (for Smith-Waterman alignment) (default: 10)</p>
<p><b>-swmaxedist</b> [<i>value</i>]</p>
<p>set maximum allowed edit distance (for Smith-Waterman alignment) (default: 0)</p>
<p><b>-query</b> [<i>filename</i>]</p>
<p>set query file name (default: undefined)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
