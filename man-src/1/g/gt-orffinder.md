---
title: "gt-orffinder(1)"
name: "gt-orffinder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-orffinder/"
description: "gt-orffinder – Identifies ORFs (open reading frames) in sequences."
---

<p>gt-orffinder – Identifies ORFs (open reading frames) in sequences.</p> <h2>SYNOPSIS</h2>
<pre><code>gt orffinder [option ...] [indexname] [GFF3_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-types</b></p>
<p>Specify regions which should be searched for open reading frames, e.g. <i>LTR_retrotransposon</i></p>
<p><b>-allorfs</b> [<i>yes|no</i>]</p>
<p>search for all ORFs instead of only the longest (default: no)</p>
<p><b>-min</b> [<i>value</i>]</p>
<p>minimum length of ORF (default: 30)</p>
<p><b>-max</b> [<i>value</i>]</p>
<p>maximum length of ORF (default: 10000)</p>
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
<p><b>-seqfile</b> [<i>filename</i>]</p>
<p>set the sequence file from which to take the sequences (default: undefined)</p>
<p><b>-encseq</b> [<i>filename</i>]</p>
<p>set the encoded sequence indexname from which to take the sequences (default: undefined)</p>
<p><b>-seqfiles</b></p>
<p>set the sequence files from which to extract the features use <i>--</i> to terminate the list of sequence files</p>
<p><b>-matchdesc</b> [<i>yes|no</i>]</p>
<p>search the sequence descriptions from the input files for the desired sequence IDs (in GFF3), reporting the first match (default: no)</p>
<p><b>-matchdescstart</b> [<i>yes|no</i>]</p>
<p>exactly match the sequence descriptions from the input files for the desired sequence IDs (in GFF3) from the beginning to the first whitespace (default: no)</p>
<p><b>-usedesc</b> [<i>yes|no</i>]</p>
<p>use sequence descriptions to map the sequence IDs (in GFF3) to actual sequence entries. If a description contains a sequence range (e.g., III:1000001..2000000), the first part is used as sequence ID (<i>III</i>) and the first range position as offset (<i>1000001</i>) (default: no)</p>
<p><b>-regionmapping</b> [<i>string</i>]</p>
<p>set file containing sequence-region to sequence file mapping (default: undefined)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
