---
title: "gt-ltrharvest(1)"
name: "gt-ltrharvest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-ltrharvest/"
description: "gt-ltrharvest – Predict LTR retrotransposons."
---

<p>gt-ltrharvest – Predict LTR retrotransposons.</p> <h2>SYNOPSIS</h2>
<pre><code>gt ltrharvest [option ...] -index &lt;indexname&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>-index</b> [<i>string</i>]</p>
<p>specify the name of the enhanced suffix array index (mandatory) (default: undefined)</p>
<p><b>-range</b> [<i>start</i> <i>end</i>]</p>
<p>specify range in the input sequence(s) in which LTR pairs are searched (default: [0..0])</p>
<p><b>-seed</b> [<i>value</i>]</p>
<p>specify minimum seed length for exact repeats (default: 30)</p>
<p><b>-minlenltr</b> [<i>value</i>]</p>
<p>specify minimum length for each LTR (default: 100)</p>
<p><b>-maxlenltr</b> [<i>value</i>]</p>
<p>specify maximum length for each LTR (default: 1000)</p>
<p><b>-mindistltr</b> [<i>value</i>]</p>
<p>specify minimum distance of LTR startpositions (default: 1000)</p>
<p><b>-maxdistltr</b> [<i>value</i>]</p>
<p>specify maximum distance of LTR startpositions (default: 15000)</p>
<p><b>-similar</b> [<i>value</i>]</p>
<p>specify similaritythreshold in range [1..100%] (default: 85.000000)</p>
<p><b>-mintsd</b> [<i>value</i>]</p>
<p>specify minimum length for each TSD (default: 4)</p>
<p><b>-maxtsd</b> [<i>value</i>]</p>
<p>specify maximum length for each TSD (default: 20)</p>
<p><b>-motif</b> [<i>string</i>]</p>
<p>specify 2 nucleotides startmotif + 2 nucleotides endmotif: <b>*</b>* (default: undefined)</p>
<p><b>-motifmis</b> [<i>value</i>]</p>
<p>specify maximum number of mismatches in motif [0,3] (default: 4)</p>
<p><b>-vic</b> [<i>value</i>]</p>
<p>specify the number of nucleotides (to the left and to the right) that will be searched for TSDs and/or motifs around 5' and 3' boundary of predicted LTR retrotransposons (default: 60)</p>
<p><b>-overlaps</b> [<i>...</i>]</p>
<p>specify no|best|all (default: best)</p>
<p><b>-xdrop</b> [<i>value</i>]</p>
<p>specify xdropbelowscore for extension-alignment (default: 5)</p>
<p><b>-mat</b> [<i>value</i>]</p>
<p>specify matchscore for extension-alignment (default: 2)</p>
<p><b>-mis</b> [<i>value</i>]</p>
<p>specify mismatchscore for extension-alignment (default: -2)</p>
<p><b>-ins</b> [<i>value</i>]</p>
<p>specify insertionscore for extension-alignment (default: -3)</p>
<p><b>-del</b> [<i>value</i>]</p>
<p>specify deletionscore for extension-alignment (default: -3)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>verbose mode (default: no)</p>
<p><b>-tabout</b> [<i>yes|no</i>]</p>
<p>show <i>old</i> tabular output instead of GFF3 on stdout (default: yes)</p>
<p><b>-seqids</b> [<i>yes|no</i>]</p>
<p>use sequence descriptions instead of sequence numbers in GFF3 output (default: no)</p>
<p><b>-md5</b> [<i>yes|no</i>]</p>
<p>add MD5 hashes to seqids in GFF3 output (default: no)</p>
<p><b>-longoutput</b> [<i>yes|no</i>]</p>
<p>additional motif/TSD output (default: no)</p>
<p><b>-out</b> [<i>string</i>]</p>
<p>specify FASTA outputfilename (default: undefined)</p>
<p><b>-outinner</b> [<i>string</i>]</p>
<p>specify FASTA outputfilename for inner regions (default: undefined)</p>
<p><b>-gff3</b> [<i>string</i>]</p>
<p>specify GFF3 outputfilename (default: undefined)</p>
<p><b>-offset</b> [<i>value</i>]</p>
<p>offset added to GFF3 coordinates (default: 0)</p>
<p><b>-scan</b> [<i>yes|no</i>]</p>
<p>scan the index sequentially instead of mapping it into memory entirely (default: yes)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>ADDITIONAL INFORMATION</h2>
<p>For detailed information, please refer to the manual of ltrharvest.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
