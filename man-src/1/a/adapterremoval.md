---
title: "AdapterRemoval(1)"
name: "adapterremoval"
section: "1"
letter: "a"
url: "/docs/linux/man/1-adapterremoval/"
description: "AdapterRemoval – Fast short-read adapter trimming and processing"
---

<p>AdapterRemoval – Fast short-read adapter trimming and processing</p> <h2>SYNOPSIS</h2>
<pre><code>AdapterRemoval [options...] --file1 &lt;filenames&gt; [--file2 &lt;filenames&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>AdapterRemoval</b> removes residual adapter sequences from single-end (SE) or paired-end (PE) FASTQ reads, optionally trimming Ns and low qualities bases and/or collapsing overlapping paired-end mates into one read. Low quality reads are filtered based on the resulting length and the number of ambigious nucleotides ('N') present following trimming. These operations may be combined with simultaneous demultiplexing using 5' barcode sequences. Alternatively, <b>AdapterRemoval</b> may attempt to reconstruct a consensus adapter sequences from paired-end data, in order to allow the identification of the adapter sequences originally used.</p>
<p>If you use this program, please cite the paper:</p> <p>Schubert, Lindgreen, and Orlando (2016). AdapterRemoval v2: rapid adapter trimming, identification, and read merging. BMC Research Notes, 12;9(1):88</p><p><i>http://bmcresnotes.biomedcentral.com/articles/10.1186/s13104-016-1900-2</i></p>
<p>For detailed documentation, please see</p> <p><i>http://adapterremoval.readthedocs.io/</i></p><h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Display summary of command-line options.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Print the version string.</dd>
</dl><dl> 
<dt><b>--file1 filename [filenames...]</b></dt> 
<dd>Read FASTQ reads from one or more files, either uncompressed, bzip2 compressed, or gzip compressed. This contains either the single-end (SE) reads or, if paired-end, the mate 1 reads. If running in paired-end mode, both <b>--file1</b> and <b>--file2</b> must be set. See the primary documentation for a list of supported formats.</dd>
</dl><dl> 
<dt><b>--file2 filename [filenames...]</b></dt> 
<dd>Read one or more FASTQ files containing mate 2 reads for a paired-end run. If specified, <b>--file1</b> must also be set.</dd>
</dl><dl> 
<dt><b>--identify-adapters</b></dt> 
<dd>Attempt to build a consensus adapter sequence from fully overlapping pairs of paired-end reads. The minimum overlap is controlled by <b>--minalignmentlength</b>. The result will be compared with the values set using <b>--adapter1</b> and <b>--adapter2</b>. No trimming is performed in this mode. Default is off.</dd>
</dl><dl> 
<dt><b>--threads n</b></dt> 
<dd>Maximum number of threads. Defaults to 1.</dd>
</dl><h3>FASTQ options</h3> <dl> 
<dt><b>--qualitybase base</b></dt> 
<dd>The Phred quality scores encoding used in input reads - either '64' for Phred+64 (Illumina 1.3+ and 1.5+) or '33' for Phred+33 (Illumina 1.8+). In addition, the value 'solexa' may be used to specify reads with Solexa encoded scores. Default is 33.</dd>
</dl><dl> 
<dt><b>--qualitybase-output base</b></dt> 
<dd>The base of the quality score for reads written by AdapterRemoval - either '64' for Phred+64 (i.e., Illumina 1.3+ and 1.5+) or '33' for Phred+33 (Illumina 1.8+). In addition, the value 'solexa' may be used to specify reads with Solexa encoded scores. However, note that quality scores are represented using Phred scores internally, and conversion to and from Solexa scores therefore result in a loss of information. The default corresponds to the value given for <b>--qualitybase</b>.</dd>
</dl><dl> 
<dt><b>--qualitymax base</b></dt> 
<dd>Specifies the maximum Phred score expected in input files, and used when writing output files. Possible values are 0 to 93 for Phred+33 encoded files, and 0 to 62 for Phred+64 encoded files. Defaults to 41.</dd>
</dl><dl> 
<dt><b>--mate-separator separator</b></dt> 
<dd>Character separating the mate number (1 or 2) from the read name in FASTQ records. Defaults to '/'.</dd>
</dl><dl> 
<dt><b>--interleaved</b></dt> 
<dd>Enables <b>--interleaved-input</b> and <b>--interleaved-output</b>.</dd>
</dl><dl> 
<dt><b>--interleaved-input</b></dt> 
<dd>If set, input is expected to be a interleaved FASTQ files specified using <b>--file1</b>, in which pairs of reads are written one after the other (e.g. read1/1, read1/2, read2/1, read2/2, etc.).</dd>
</dl><dl> 
<dt><b>--interleaved-ouput</b></dt> 
<dd>Write paired-end reads to a single file, interleaving mate 1 and mate 2 reads. By default, this file is named <b>basename.paired.truncated</b>, but this may be changed using the <b>--output1</b> option.</dd>
</dl><dl> 
<dt><b>--combined-output</b></dt> 
<dd>Write all reads into the files specified by <b>--output1</b> and <b>--output2</b>. The sequences of reads discarded due to quality filters or read merging are replaced with a single 'N' with Phred score 0. This option can be combined with <b>--interleaved-output</b> to write PE reads to a single output file specified with <b>--output1</b>.</dd>
</dl><h3>Output file options</h3> <dl> 
<dt><b>--basename filename</b></dt> 
<dd>Prefix used for the naming output files, unless these names have been overridden using the corresponding command-line option (see below).</dd>
</dl><dl> 
<dt><b>--settings file</b></dt> 
<dd>Output file containing information on the parameters used in the run as well as overall statistics on the reads after trimming. Default filename is 'basename.settings'.</dd>
</dl><dl> 
<dt><b>--output1 file</b></dt> 
<dd>Output file containing trimmed mate1 reads. Default filename is 'basename.pair1.truncated' for paired-end reads, 'basename.truncated' for single-end reads, and 'basename.paired.truncated' for interleaved paired-end reads.</dd>
</dl><dl> 
<dt><b>--output2 file</b></dt> 
<dd>Output file containing trimmed mate 2 reads when <b>--interleaved-output</b> is not enabled. Default filename is 'basename.pair2.truncated' in paired-end mode.</dd>
</dl><dl> 
<dt><b>--singleton file</b></dt> 
<dd>Output file to which containing paired reads for which the mate has been discarded. Default filename is 'basename.singleton.truncated'.</dd>
</dl><dl> 
<dt><b>--outputcollapsed file</b></dt> 
<dd>If --collapsed is set, contains overlapping mate-pairs which have been merged into a single read (PE mode) or reads for which the adapter was identified by a minimum overlap, indicating that the entire template molecule is present. This does not include which have subsequently been trimmed due to low-quality or ambiguous nucleotides. Default filename is 'basename.collapsed'</dd>
</dl><dl> 
<dt><b>--outputcollapsedtruncated file</b></dt> 
<dd>Collapsed reads (see --outputcollapsed) which were trimmed due the presence of low-quality or ambiguous nucleotides. Default filename is 'basename.collapsed.truncated'.</dd>
</dl><dl> 
<dt><b>--discarded file</b></dt> 
<dd>Contains reads discarded due to the --minlength, --maxlength or --maxns options. Default filename is 'basename.discarded'.</dd>
</dl><h3>Output compression options</h3> <dl> 
<dt><b>--gzip</b></dt> 
<dd>If set, all FASTQ files written by AdapterRemoval will be gzip compressed using the compression level specified using <b>--gzip-level</b>. The extension &quot;.gz&quot; is added to files for which no filename was given on the command-line. Defaults to off.</dd>
</dl><dl> 
<dt><b>--gzip-level level</b></dt> 
<dd>Determines the compression level used when gzip'ing FASTQ files. Must be a value in the range 0 to 9, with 0 disabling compression and 9 being the best compression. Defaults to 6.</dd>
</dl><dl> 
<dt><b>--bzip2</b></dt> 
<dd>If set, all FASTQ files written by AdapterRemoval will be bzip2 compressed using the compression level specified using <b>--bzip2-level</b>. The extension &quot;.bz2&quot; is added to files for which no filename was given on the command-line. Defaults to off.</dd>
</dl><dl> 
<dt><b>--bzip2-level level</b></dt> 
<dd>Determines the compression level used when bzip2'ing FASTQ files. Must be a value in the range 1 to 9, with 9 being the best compression. Defaults to 9.</dd>
</dl><h3>FASTQ trimming options</h3> <dl> 
<dt><b>--adapter1 adapter</b></dt> 
<dd>Adapter sequence expected to be found in mate 1 reads, specified in read direction. For a detailed description of how to provide the appropriate adapter sequences, see the &quot;Adapters&quot; section of the online documentation. Default is AGATCGGAAGAGCACACGTCTGAACTCCAGTCACNNNNNNATCTCGTATGCCGTCTTCTGCTTG.</dd>
</dl><dl> 
<dt><b>--adapter2 adapter</b></dt> 
<dd>Adapter sequence expected to be found in mate 2 reads, specified in read direction. For a detailed description of how to provide the appropriate adapter sequences, see the &quot;Adapters&quot; section of the online documentation. Default is AGATCGGAAGAGCGTCGTGTAGGGAAAGAGTGTAGATCTCGGTGGTCGCCGTATCATT.</dd>
</dl><dl> 
<dt><b>--adapter-list filename</b></dt> 
<dd>Read one or more adapter sequences from a table. The first two columns (separated by whitespace) of each line in the file are expected to correspond to values passed to --adapter1 and --adapter2. In single-end mode, only column one is required. Lines starting with '#' are ignored. When multiple rows are found in the table, AdapterRemoval will try each adapter (pair), and select the best aligning adapters for each FASTQ read processed.</dd>
</dl><dl> 
<dt><b>--minadapteroverlap length</b></dt> 
<dd>In single-end mode, reads are only trimmed if the overlap between read and the adapter is at least X bases long, not counting ambiguous nucleotides (N); this is independent of the <b>--minalignmentlength</b> when using <b>--collapse</b>, allowing a conservative selection of putative complete inserts in single-end mode, while ensuring that all possible adapter contamination is trimmed. The default is 0.</dd>
</dl><dl> 
<dt><b>--mm mismatchrate</b></dt> 
<dd>The allowed fraction of mismatches allowed in the aligned region. If the value is less than 1, then the value is used directly. If <b>`--mismatchrate</b> is greater than 1, the rate is set to 1 / <b>--mismatchrate</b>. The default setting is 3 when trimming adapters, corresponding to a maximum mismatch rate of 1/3, and 10 when using <b>--identify-adapters</b>.</dd>
</dl><dl> 
<dt><b>--shift n</b></dt> 
<dd>To allow for missing bases in the 5' end of the read, the program can let the alignment slip <b>--shift</b> bases in the 5' end. This corresponds to starting the alignment maximum <b>--shift</b> nucleotides into read2 (for paired-end) or the adapter (for single-end). The default is 2.</dd>
</dl><dl> 
<dt><b>--trim5p n [n]</b></dt> 
<dd>Trim the 5' of reads by a fixed amount after removing adapters, but before carrying out quality based trimming. Specify one value to trim mate 1 and mate 2 reads the same amount, or two values separated by a space to trim each mate different amounts. Off by default.</dd>
</dl><dl> 
<dt><b>--trim3p n [n]</b></dt> 
<dd>Trim the 3' of reads by a fixed amount. See <b>--trim5p</b>.</dd>
</dl><dl> 
<dt><b>--trimns</b></dt> 
<dd>Trim consecutive Ns from the 5' and 3' termini. If quality trimming is also enabled (<b>--trimqualities</b>), then stretches of mixed low-quality bases and/or Ns are trimmed.</dd>
</dl><dl> 
<dt><b>--maxns n</b></dt> 
<dd>Discard reads containing more than <b>--max</b> ambiguous bases ('N') after trimming. Default is 1000.</dd>
</dl><dl> 
<dt><b>--trimqualities</b></dt> 
<dd>Trim consecutive stretches of low quality bases (threshold set by <b>--minquality</b>) from the 5' and 3' termini. If trimming of Ns is also enabled (<b>--trimns</b>), then stretches of mixed low-quality bases and Ns are trimmed.</dd>
</dl><dl> 
<dt><b>--trimwindows window_size</b></dt> 
<dd>Trim low quality bases using a sliding window based approach inspired by <b>sickle</b> with the given window size. See the &quot;Window based quality trimming&quot; section of the manual page for a description of this algorithm.</dd>
</dl><dl> 
<dt><b>--minquality minimum</b></dt> 
<dd>Set the threshold for trimming low quality bases using <b>--trimqualities</b> and <b>--trimwindows</b>. Default is 2.</dd>
</dl><dl> 
<dt><b>--preserve5p</b></dt> 
<dd>If set, bases at the 5p will not be trimmed by <b>--trimns</b>, <b>--trimqualities</b>, and <b>--trimwindows</b>. Collapsed reads will not be quality trimmed when this option is enabled.</dd>
</dl><dl> 
<dt><b>--minlength length</b></dt> 
<dd>Reads shorter than this length are discarded following trimming. Defaults to 15.</dd>
</dl><dl> 
<dt><b>--maxlength length</b></dt> 
<dd>Reads longer than this length are discarded following trimming. Defaults to 4294967295.</dd>
</dl><h3>FASTQ merging options</h3> <dl> 
<dt><b>--collapse</b></dt> 
<dd>In paired-end mode, merge overlapping mates into a single and recalculate the quality scores. In single-end mode, attempt to identify templates for which the entire sequence is available. In both cases, complete &quot;collapsed&quot; reads are written with a 'M_' name prefix, and &quot;collapsed&quot; reads which are trimmed due to quality settings are written with a 'MT_' name prefix. The overlap needs to be at least <b>--minalignmentlength</b> nucleotides, with a maximum number of mismatches determined by <b>--mm</b>.</dd>
</dl><dl> 
<dt><b>--minalignmentlength length</b></dt> 
<dd>The minimum overlap between mate 1 and mate 2 before the reads are collapsed into one, when collapsing paired-end reads, or when attempting to identify complete template sequences in single-end mode. Default is 11.</dd>
</dl><dl> 
<dt><b>--seed seed</b></dt> 
<dd>When collaping reads at positions where the two reads differ, and the quality of the bases are identical, AdapterRemoval will select a random base. This option specifies the seed used for the random number generator used by AdapterRemoval. This value is also written to the settings file. Note that setting the seed is not reliable in multithreaded mode, since the order of operations is non-deterministic.</dd>
</dl><dl> 
<dt><b>--collapse-deterministic</b></dt> 
<dd>Enable deterministic mode; currently only affects --collapse, different overlapping bases with equal quality are set to N quality 0, instead of being randomly sampled. Setting this option also sets --collapse.</dd>
</dl><dl> 
<dt><b>--collapse-conservatively</b></dt> 
<dd>Alternative merging algorithm inspired by FASTQ-join: For matching overlapping bases, the highest quality score is used. For mismatching overlapping bases, the highest quality base is used and the quality is set to the absolute difference in Phred-score between the two bases. For mismatching bases with identical quality scores, the base is set to 'N' and the quality score to 0 (Phred-encoded). Setting this option also sets --collapse.</dd>
</dl><h3>FASTQ demultiplexing options</h3> <dl> 
<dt><b>--barcode-list filename</b></dt> 
<dd>Perform demultiplxing using table of one or two fixed-length barcodes for SE or PE reads. The table is expected to contain 2 or 3 columns, the first of which represent the name of a given sample, and the second and third of which represent the mate 1 and (optionally) the mate 2 barcode sequence. For a detailed description, see the &quot;Demultiplexing&quot; section of the online documentation.</dd>
</dl><dl> 
<dt><b>--barcode-mm n</b></dt> 
 
<dt><b>Maximum number of mismatches allowed when counting mismatches in both the mate 1 and the mate 2 barcode for paired reads.</b></dt> 

</dl><dl> 
<dt><b>--barcode-mm-r1 n</b></dt> 
<dd>Maximum number of mismatches allowed for the mate 1 barcode; if not set, this value is equal to the <b>--barcode-mm</b> value; cannot be higher than the <b>--barcode-mm</b> value.</dd>
</dl><dl> 
<dt><b>--barcode-mm-r2 n</b></dt> 
<dd>Maximum number of mismatches allowed for the mate 2 barcode; if not set, this value is equal to the <b>--barcode-mm</b> value; cannot be higher than the <b>--barcode-mm</b> value.</dd>
</dl><dl> 
<dt><b>--demultiplex-only</b></dt> 
<dd>Only carry out demultiplexing using the list of barcodes supplied with --barcode-list. No other processing is done.</dd>
</dl><h2>WINDOW BASED QUALITY TRIMMING</h2>
<p>As of v2.2.2, AdapterRemoval implements sliding window based approach to quality based base-trimming inspired by <b>sickle</b>. If <b>window_size</b> is greater than or equal to 1, that number is used as the window size for all reads. If <b>window_size</b> is a number greater than or equal to 0 and less than 1, then that number is multiplied by the length of individual reads to determine the window size. If the window length is zero or is greater than the current read length, then the read length is used instead.</p>
<p>Reads are trimmed as follows for a given window size:</p> <dl> 
<dt>1.</dt> 
<dd>The new 5' is determined by locating the first window where both the average quality and the quality of the first base in the window is greater than <b>--minquality</b>.</dd> 
<dt>2.</dt> 
<dd>The new 3' is located by sliding the first window right, until the average quality becomes less than or equal to <b>--minquality</b>. The new 3' is placed at the last base in that window where the quality is greater than or equal to <b>--minquality</b>.</dd> 
<dt>3.</dt> 
<dd>If no 5' position could be determined, the read is discarded.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p>AdapterRemoval exists with status 0 if the program ran succesfully, and with a non-zero exit code if any errors were encountered. Do not use the output from AdapterRemoval if the program returned a non-zero exit code!</p> <h2>REPORTING BUGS</h2>
<p>Please report any bugs using the AdapterRemoval issue-tracker:</p>
<p><i>https://github.com/MikkelSchubert/adapterremoval/issues</i></p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;<i>http://www.gnu.org/licenses/</i>&gt;.</p> <h2>AUTHOR</h2>
<p>Mikkel Schubert; Stinus Lindgreen</p> <h2>COPYRIGHT</h2>
<p>2017, Mikkel Schubert; Stinus Lindgreen</p>
