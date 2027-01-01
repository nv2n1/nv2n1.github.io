---
title: "gt-hop(1)"
name: "gt-hop"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-hop/"
description: "gt-hop – Cognate sequence-based homopolymer error correction."
---

<p>gt-hop – Cognate sequence-based homopolymer error correction.</p> <h2>SYNOPSIS</h2>
<pre><code>gt hop -&lt;mode&gt; -c &lt;encseq&gt; -map &lt;sam/bam&gt; -reads &lt;fastq&gt; [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-c</b> [<i>string</i>]</p>
<p>cognate sequence (encoded using gt encseq encode)</p>
<p><b>-map</b> [<i>string</i>]</p>
<p>mapping of reads to the cognate sequence it must be in SAM/BAM format, and sorted by coordinate (can be prepared e.g. using: samtools sort)</p>
<p><b>-sam</b> [<i>yes|no</i>]</p>
<p>mapping file is SAM default: BAM</p>
<p><b>-aggressive</b> [<i>yes|no</i>]</p>
<p>correct as much as possible</p>
<p><b>-moderate</b> [<i>yes|no</i>]</p>
<p>mediate between sensitivity and precision</p>
<p><b>-conservative</b> [<i>yes|no</i>]</p>
<p>correct only most likely errors</p>
<p><b>-expert</b> [<i>yes|no</i>]</p>
<p>manually select correction criteria</p>
<p><b>-reads</b></p>
<p>uncorrected read file(s) in FastQ format; the corrected reads are output in the currect working directory in files which are named as the input files, each prepended by a prefix (see -outprefix option) -reads allows one to output the reads in the same order as in the input and is mandatory if the SAM contains more than a single primary alignment for each read (e.g. output of bwasw) see also -o option as an alternative</p>
<p><b>-outprefix</b> [<i>string</i>]</p>
<p>prefix for output filenames (corrected reads)when -reads is specified the prefix is prepended to each input filename (default: hop_)</p>
<p><b>-o</b> [<i>string</i>]</p>
<p>output file for corrected reads (see also -reads/-outprefix) if -o is used, reads are output in a single file in the order they are found in the SAM file (which usually differ from the original order) this will only work if the reads were aligned with a software which only includes 1 alignment for each read (e.g. bwa) (default: undefined)</p>
<p><b>-hmin</b> [<i>value</i>]</p>
<p>minimal homopolymer length in cognate sequence (default: 3)</p>
<p><b>-read-hmin</b> [<i>value</i>]</p>
<p>minimal homopolymer length in reads (default: 2)</p>
<p><b>-qmax</b> [<i>value</i>]</p>
<p>maximal average quality of homopolymer in a read (default: 120)</p>
<p><b>-altmax</b> [<i>value</i>]</p>
<p>max support of alternate homopol. length; e.g. 0.8 means: do not correct any read if homop. length in more than 80%% of the reads has the same value, different from the cognate if altmax is set to 1.0 reads are always corrected (default: 0.800000)</p>
<p><b>-cogmin</b> [<i>value</i>]</p>
<p>min support of cognate sequence homopol. length; e.g. 0.1 means: do not correct any read if cognate homop. length is not present in at least 10%% of the reads if cogmin is set to 0.0 reads are always corrected</p>
<p><b>-mapqmin</b> [<i>value</i>]</p>
<p>minimal mapping quality (default: 21)</p>
<p><b>-covmin</b> [<i>value</i>]</p>
<p>minimal coverage; e.g. 5 means: do not correct any read if coverage (number of reads mapped over whole homopolymer) is less than 5 if covmin is set to 1 reads are always corrected (default: 1)</p>
<p><b>-allow-muliple</b> [<i>yes|no</i>]</p>
<p>allow multiple corrections in a read (default: no)</p>
<p><b>-clenmax</b> [<i>value</i>]</p>
<p>maximal correction length default: unlimited</p>
<p><b>-ann</b> [<i>string</i>]</p>
<p>annotation of cognate sequence it must be sorted by coordinates on the cognate sequence (this can be e.g. done using: gt gff3 -sort) if -ann is used, corrections will be limited to homopolymers startingor ending inside the feature type indicated by -ft optionformat: sorted GFF3 (default: undefined)</p>
<p><b>-ft</b> [<i>string</i>]</p>
<p>feature type to use when -ann option is specified (default: CDS)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>Correction mode:</p>
<p>One of the options <i>-aggressive</i>, <i>-moderate</i>, <i>-conservative</i> or <i>-expert</i> must be selected.</p>
<p>The <i>-aggressive</i>, <i>-moderate</i> and <i>-conservative</i> modes are presets of the criteria by which it is decided if an observed discrepancy in homopolymer length between cognate sequence and a read shall be corrected or not. A description of the single criteria is provided by using the <i>-help+</i>' option. The presets are equivalent to the following settings:</p>
 <pre>                    -aggressive    -moderate      -conservative
-hmin               3              3              3
-read-hmin          1              1              2
-altmax             1.00           0.99           0.80
-refmin             0.00           0.00           0.10
-mapqmin            0              10             21
-covmin             1              1              1
-clenmax            unlimited      unlimited      unlimited
-allow-multiple     yes            yes            no</pre> <p>The aggressive mode tries to maximize the sensitivity, the conservative mode to minimize the false positives. An even more conservative set of corrections can be achieved using the <i>-ann</i> option (see <i>-help+</i>).</p>
<p>The <i>-expert</i> mode allows one to manually set each parameter; the default values are the same as in the <i>-conservative</i> mode.</p>
<p>(Finally, for evaluation purposes only, the <i>-state-of-truth</i> mode can be used: this mode assumes that the sequenced genome has been specified as cognate sequence and outputs an ideal list of corrections.)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
