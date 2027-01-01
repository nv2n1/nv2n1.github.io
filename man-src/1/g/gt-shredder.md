---
title: "gt-shredder(1)"
name: "gt-shredder"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-shredder/"
description: "gt-shredder – Shredder sequence file(s) into consecutive pieces of random length."
---

<p>gt-shredder – Shredder sequence file(s) into consecutive pieces of random length.</p> <h2>SYNOPSIS</h2>
<pre><code>gt shredder [option ...] [sequence_file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-coverage</b> [<i>value</i>]</p>
<p>set the number of times the sequence_file is shreddered (default: 1)</p>
<p><b>-minlength</b> [<i>value</i>]</p>
<p>set the minimum length of the shreddered fragments (default: 300)</p>
<p><b>-maxlength</b> [<i>value</i>]</p>
<p>set the maximum length of the shreddered fragments (default: 700)</p>
<p><b>-overlap</b> [<i>value</i>]</p>
<p>set the overlap between consecutive pieces (default: 0)</p>
<p><b>-sample</b> [<i>value</i>]</p>
<p>take samples of the generated sequences pieces with the given probability (default: 1.000000)</p>
<p><b>-clipdesc</b> [<i>yes|no</i>]</p>
<p>clip descriptions after first space (fooled by <i>\t</i>, <i>\n</i> etc) adds offset and length to ensure unique identifier (default: no)</p>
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
<p>Each sequence given in <i>sequence_file</i> is shreddered into consecutive pieces of random length (between <i>-minlength</i> and <i>-maxlength</i>) until it is consumed. By this means the last shreddered fragment of a given sequence can be shorter than the argument to option <i>-minlength</i>. To get rid of such fragments use gt seqfilter (see example below).</p> <h2>EXAMPLES:</h2>
<p>Shredder a given BAC:</p>
 <pre>$ gt shredder U89959_genomic.fas &gt; fragments.fas</pre> <p>Shredder an EST collection into pieces between 50 and 100 bp and get rid of all (terminal) fragments shorter than 50 bp:</p>
 <pre>$ gt shredder -minlength 50 -maxlength 100 U89959_ests.fas \
  | gt seqfilter -minlength 50 - &gt; fragments.fas
# 130 out of 1260 sequences have been removed (10.317%)</pre> <p>Shredder an EST collection and show only random 10% of the resulting fragments:</p>
 <pre>$ gt shredder -sample 0.1 U89959_ests.fas</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
