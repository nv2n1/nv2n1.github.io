---
title: "gt-tirvish(1)"
name: "gt-tirvish"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-tirvish/"
description: "gt-tirvish – Identify Terminal Inverted Repeat (TIR) elements,such as DNA transposons."
---

<p>gt-tirvish – Identify Terminal Inverted Repeat (TIR) elements,such as DNA transposons.</p> <h2>SYNOPSIS</h2>
<pre><code>gt tirvish [option ...] -index INDEXNAME</code></pre><h2>DESCRIPTION</h2>
<p><b>-index</b> [<i>string</i>]</p>
<p>specify the name of the enhanced suffix array index (mandatory) (default: undefined)</p>
<p><b>-seed</b> [<i>value</i>]</p>
<p>specify minimum seed length for exact repeats (default: 20)</p>
<p><b>-mintirlen</b> [<i>value</i>]</p>
<p>specify minimum length for each TIR (default: 100)</p>
<p><b>-maxtirlen</b> [<i>value</i>]</p>
<p>specify maximum length for each TIR (default: 1000)</p>
<p><b>-mintirdist</b> [<i>value</i>]</p>
<p>specify minimum distance of TIRs (default: 500)</p>
<p><b>-maxtirdist</b> [<i>value</i>]</p>
<p>specify maximum distance of TIRs (default: 10000)</p>
<p><b>-mat</b> [<i>value</i>]</p>
<p>specify matchscore for extension-alignment (default: 2)</p>
<p><b>-mis</b> [<i>value</i>]</p>
<p>specify mismatchscore for extension-alignment (default: -2)</p>
<p><b>-ins</b> [<i>value</i>]</p>
<p>specify insertionscore for extension-alignment (default: -3)</p>
<p><b>-del</b> [<i>value</i>]</p>
<p>specify deletionscore for extension-alignment (default: -3)</p>
<p><b>-xdrop</b> [<i>value</i>]</p>
<p>specify xdropbelowscore for extension-alignment (default: 5)</p>
<p><b>-similar</b> [<i>value</i>]</p>
<p>specify TIR similarity threshold in therange [1..100%] (default: 85.000000)</p>
<p><b>-overlaps</b> [<i>...</i>]</p>
<p>specify no|best|longest|all (default: best)</p>
<p><b>-mintsd</b> [<i>value</i>]</p>
<p>specify minimum length for each TSD (default: 2)</p>
<p><b>-maxtsd</b> [<i>value</i>]</p>
<p>specify maximum length for each TSD (default: 11)</p>
<p><b>-vic</b> [<i>value</i>]</p>
<p>specify the number of nucleotides (to the left and to the right) that will be searched for TSDs around 5' and 3' boundary of predicted TIRs (default: 60)</p>
<p><b>-hmms</b></p>
<p>profile HMM models for domain detection (separate by spaces, finish with --) in HMMER3 format Omit this option to disable pHMM search.</p>
<p><b>-pdomevalcutoff</b> [<i>value</i>]</p>
<p>global E-value cutoff for pHMM search default 1E-6</p>
<p><b>-pdomcutoff</b> [<i>...</i>]</p>
<p>model-specific score cutoff choose from TC (trusted cutoff) | GA (gathering cutoff) | NONE (no cutoffs) (default: GA)</p>
<p><b>-maxgaplen</b> [<i>value</i>]</p>
<p>maximal allowed gap size between fragments (in amino acids) when chaining pHMM hits for a protein domain (default: 50)</p>
<p><b>-refseqs</b> [<i>string</i>]</p>
<p>specify the name of the gene sequences to scan for inside candidates (default: undefined)</p>
<p><b>-seqids</b> [<i>yes|no</i>]</p>
<p>use sequence descriptions instead of sequence numbers in GFF3 output (default: yes)</p>
<p><b>-md5</b> [<i>yes|no</i>]</p>
<p>add MD5 hashes to seqids in GFF3 output (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
