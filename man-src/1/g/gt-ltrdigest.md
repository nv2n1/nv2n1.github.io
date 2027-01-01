---
title: "gt-ltrdigest(1)"
name: "gt-ltrdigest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-ltrdigest/"
description: "gt-ltrdigest – Identifies and annotates sequence features in LTR retrotransposon candidates."
---

<p>gt-ltrdigest – Identifies and annotates sequence features in LTR retrotransposon candidates.</p> <h2>SYNOPSIS</h2>
<pre><code>gt ltrdigest [option ...] gff3_file</code></pre><h2>DESCRIPTION</h2>
<p><b>-outfileprefix</b> [<i>string</i>]</p>
<p>prefix for output files (e.g. <i>foo</i> will create files called <i>foo_*.csv</i> and <i>foo_*.fas</i>) Omit this option for GFF3 output only.</p>
<p><b>-metadata</b> [<i>yes|no</i>]</p>
<p>output metadata (run conditions) to separate file (default: yes)</p>
<p><b>-seqnamelen</b> [<i>value</i>]</p>
<p>set maximal length of sequence names in FASTA headers (e.g. for clustalw or similar tools) (default: 20)</p>
<p><b>-pptlen</b> [<i>start</i> <i>end</i>]</p>
<p>required PPT length range (default: [8..30])</p>
<p><b>-uboxlen</b> [<i>start</i> <i>end</i>]</p>
<p>required U-box length range (default: [3..30])</p>
<p><b>-uboxdist</b> [<i>value</i>]</p>
<p>allowed U-box distance range from PPT (default: 0)</p>
<p><b>-pptradius</b> [<i>value</i>]</p>
<p>radius around beginning of 3' LTR to search for PPT (default: 30)</p>
<p><b>-pptrprob</b> [<i>value</i>]</p>
<p>purine emission probability inside PPT (default: 0.970000)</p>
<p><b>-pptyprob</b> [<i>value</i>]</p>
<p>pyrimidine emission probability inside PPT (default: 0.030000)</p>
<p><b>-pptgprob</b> [<i>value</i>]</p>
<p>background G emission probability outside PPT (default: 0.250000)</p>
<p><b>-pptcprob</b> [<i>value</i>]</p>
<p>background C emission probability outside PPT (default: 0.250000)</p>
<p><b>-pptaprob</b> [<i>value</i>]</p>
<p>background A emission probability outside PPT (default: 0.250000)</p>
<p><b>-ppttprob</b> [<i>value</i>]</p>
<p>background T emission probability outside PPT (default: 0.250000)</p>
<p><b>-pptuprob</b> [<i>value</i>]</p>
<p>U/T emission probability inside U-box (default: 0.910000)</p>
<p><b>-trnas</b> [<i>filename</i>]</p>
<p>tRNA library in multiple FASTA format for PBS detection Omit this option to disable PBS search.</p>
<p><b>-pbsalilen</b> [<i>start</i> <i>end</i>]</p>
<p>required PBS/tRNA alignment length range (default: [11..30])</p>
<p><b>-pbsoffset</b> [<i>start</i> <i>end</i>]</p>
<p>allowed PBS offset from LTR boundary range (default: [0..5])</p>
<p><b>-pbstrnaoffset</b> [<i>start</i> <i>end</i>]</p>
<p>allowed PBS/tRNA 3' end alignment offset range (default: [0..5])</p>
<p><b>-pbsmaxedist</b> [<i>value</i>]</p>
<p>maximal allowed PBS/tRNA alignment unit edit distance (default: 1)</p>
<p><b>-pbsradius</b> [<i>value</i>]</p>
<p>radius around end of 5' LTR to search for PBS (default: 30)</p>
<p><b>-hmms</b></p>
<p>profile HMM models for domain detection (separate by spaces, finish with --) in HMMER3 format Omit this option to disable pHMM search.</p>
<p><b>-pdomevalcutoff</b> [<i>value</i>]</p>
<p>global E-value cutoff for pHMM search default 1E-6</p>
<p><b>-pdomcutoff</b> [<i>...</i>]</p>
<p>model-specific score cutoff choose from TC (trusted cutoff) | GA (gathering cutoff) | NONE (no cutoffs) (default: NONE)</p>
<p><b>-aliout</b> [<i>yes|no</i>]</p>
<p>output pHMM to amino acid sequence alignments (default: no)</p>
<p><b>-aaout</b> [<i>yes|no</i>]</p>
<p>output amino acid sequences for protein domain hits (default: no)</p>
<p><b>-allchains</b> [<i>yes|no</i>]</p>
<p>output features from all chains and unchained features, labeled with chain numbers (default: no)</p>
<p><b>-maxgaplen</b> [<i>value</i>]</p>
<p>maximal allowed gap size between fragments (in amino acids) when chaining pHMM hits for a protein domain (default: 50)</p>
<p><b>-force_recreate</b> [<i>yes|no</i>]</p>
<p>force recreation of hmmpressed profiles (default: no)</p>
<p><b>-pbsmatchscore</b> [<i>value</i>]</p>
<p>match score for PBS/tRNA alignments (default: 5)</p>
<p><b>-pbsmismatchscore</b> [<i>value</i>]</p>
<p>mismatch score for PBS/tRNA alignments (default: -10)</p>
<p><b>-pbsinsertionscore</b> [<i>value</i>]</p>
<p>insertion score for PBS/tRNA alignments (default: -20)</p>
<p><b>-pbsdeletionscore</b> [<i>value</i>]</p>
<p>deletion score for PBS/tRNA alignments (default: -20)</p>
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
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
