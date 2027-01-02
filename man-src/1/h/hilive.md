---
title: "hilive(1)"
name: "hilive"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hilive/"
description: "hilive – Realtime Alignment of Illumina Reads"
---

<p>hilive – Realtime Alignment of Illumina Reads</p> <h2>SYNOPSIS</h2>
<pre><code>hilive [options]</code></pre><h2>DESCRIPTION</h2>
<p>HiLive is a read mapping tool that maps Illumina HiSeq (or comparable) reads to a reference genome right in the moment when they are produced. This means, read mapping is finished as soon as the sequencer is finished generating the data.</p> <h2>OPTIONS</h2> <h3>REQUIRED OPTIONS:</h3>
<dl> 
<dt><b>-b</b> [--bcl-dir]</dt> 
<dd>Illumina's BaseCalls directory which contains the sequence information of the reads.</dd> 
<dt><b>-i</b> [--index]</dt> 
<dd>Path to the HiLive index.</dd> 
<dt><b>-r</b> [--reads]</dt> 
<dd>Length and types of the read segments.</dd>
</dl>
<p>Required options might be specified either on the command line or in the config file.</p> <h3>GENERAL OPTIONS:</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Print this help message and exit.</dd> 
<dt><b>-l</b> [ <b>--license</b> ]</dt> 
<dd>Print license information and exit.</dd> 
<dt><b>-c</b> [ <b>--config</b> ] arg</dt> 
<dd>Path to a config file. Config file is in .ini format. Duplicate keys are not permitted. Instead, use comma-separated lists. Parameters obtained from the command line are prioritized over settings made in the config file.</dd> 
<dt>Example for a config.ini:</dt> 
<dd>bcl-dir=./BaseCalls lanes=1 out-cycle=50,100</dd> 
<dt><b>--runinfo</b> arg</dt> 
<dd>Path to Illumina's runInfo.xml file. If specified, read lengths, lane count and tile count are automatically set in accordance with the sequencing run. Parameters obtained from the command line or config file are prioritized over settings obtained from the runInfo.xml.</dd> 
<dt><b>--continue</b> arg</dt> 
<dd>Continue an interrupted HiLive run from a specified cycle. We strongly recommend to load the config file that was automatically created for the original run to continue with identical settings. This config file (hilive_config.ini) can be found in the temporary directory specified with <b>--temp-dir</b>.</dd>
</dl> <h3>SEQUENCING OPTIONS:</h3>
<dl> 
<dt><b>-b</b> [ <b>--bcl-dir</b> ] arg</dt> 
<dd>Illumina's BaseCalls directory which contains the sequence information of the reads.</dd> 
<dt><b>-l</b> [ <b>--lanes</b> ] arg</dt> 
<dd>Specify the lanes to be considered for read alignment. [Default: 1-8]</dd> 
<dt><b>-t</b> [ <b>--tiles</b> ] arg</dt> 
<dd>Specify the tiles to be considered for read alignment. [Default: [1-2][1-3][01-16] (96 tiles)]</dd> 
<dt><b>-T</b> [ <b>--max-tile</b> ] arg</dt> 
<dd>Specify the highest tile number. The tile numbers will be computed by this number, considering the correct surface count, swath count and tile count for Illumina sequencing. This parameter serves as a shortcut for <b>--tiles</b>.</dd> 
<dt>Example:</dt> 
<dd><b>--max-tile</b> 2216</dd> 
<dt>will activate all tiles in</dt> 
<dd>[1-2][1-2][01-16].</dd> 
<dt><b>-r</b> [ <b>--reads</b> ] arg</dt> 
<dd>Length and types of the read segments. Each segment is either a read ('R') or a barcode ('B'). Please give the segments in the correct order as they are produced by the sequencing machine. [REQUIRED]</dd> 
<dt>Example:</dt> 
<dd><b>--reads</b> 101R,8B,8B,101R</dd> 
<dt>specifies paired-end sequencing with</dt> 
<dd>2x101bp reads and 2x8bp barcodes.</dd> 
<dt><b>-B</b> [ <b>--barcodes</b> ] arg</dt> 
<dd>Barcode(s) of the sample(s) to be considered for read alignment. Barcodes must match the barcode length(s) as specified with <b>--reads</b>. Delimit different segments of the same barcodes by '-' and different barcodes by ','. [Default: All barcodes]</dd> 
<dt>Example:</dt> 
<dd><b>-b</b> ACCG-ATTG,ATGT-TGAC</dd>
<dd>for two different barcodes of length 2x4bp.</dd></dl>
<dl> 
<dt><b>--run-id</b> arg</dt> 
<dd>ID of the sequencing run. Should be obtained from runInfo.xml.</dd> 
<dt><b>--flowcell-id</b> arg</dt> 
<dd>ID of the flowcell. Should be obtained from runInfo.xml.</dd> 
<dt><b>--instrument-id</b> arg</dt> 
<dd>ID of the sequencing machine. Should be obtained from runInfo.xml.</dd>
</dl> <h3>REPORT OPTIONS:</h3>
<dl> 
<dt><b>-o</b> [ <b>--out-dir</b> ] arg</dt> 
<dd>Path to the directory that is used for the output files. The directory will be created if it does not exist. [Default: ./out]</dd> 
<dt><b>-f</b> [ <b>--out-format</b> ] arg</dt> 
<dd>Format of the output files. Currently, SAM and BAM format are supported. [Default: BAM]</dd> 
<dt><b>-O</b> [ <b>--out-cycles</b> ] arg</dt> 
<dd>Cycles for that alignment output is written. The respective temporary files are kept. [Default: write only after the last cycle]</dd> 
<dt><b>-M</b> [ <b>--out-mode</b> ] arg</dt> 
<dd>The output mode. [Default: ANYBEST] [ALL|A]: Report all found alignments. [BESTN#|N#]: Report the # best found alignments. [ALLBEST|H]: Report all found alignments with the best score. [ANYBEST|B]: Report one best alignment. [UNIQUE|U]: Report only unique alignments.</dd> 
<dt><b>--report-unmapped</b></dt> 
<dd>Activate reporting unmapped reads. [Default: false]</dd> 
<dt><b>--extended-cigar</b></dt> 
<dd>Activate extended CIGAR format for the alignment output files ('=' for matches and 'X' for mismatches instead of using 'M' for both). [Default: false]</dd> 
<dt><b>--force-resort</b></dt> 
<dd>Always sort temporary alignment files before writing output. Existing sorted align files are overwritten. This is only necessary if the temp directory is used more than once for new alignments. In general, this is not recommended for most applications. [Default: false (only sort if no sorted files exist)]</dd> 
<dt><b>--max-softclip-ratio</b> arg</dt> 
<dd>Maximal relative length of the front softclip (only relevant during output) [Default: 0.2]</dd> 
<dt>Further explanation:</dt> 
<dd>HiLive uses an approach that requires one exact match of a k-mer at the beginning of an alignment. This can lead to unaligned regions at the beginning of the read which we report as 'softclips'. With this parameter, you can control the maximal length of this region.</dd>
</dl> <h3>ALIGNMENT OPTIONS:</h3>
<dl> 
<dt><b>-i</b> [ <b>--index</b> ] arg</dt> 
<dd>Path to the HiLive index. Please use the executable 'hilive-build' to create a new HiLive index that is delivered with this program. The index consists of several files with the same prefix. Please include the file prefix when specifying the index location.</dd> 
<dt><b>-m</b> [ <b>--align-mode</b> ] arg</dt> 
<dd>Alignment mode to balance speed and accuracy [very-fast|fast|balanced|accurate| very-accurate]. This selected mode automatically sets other parameters. Individually configured parameters are prioritized over settings made by selecting an alignment mode. [Default: balanced]</dd> 
<dt><b>--anchor-length</b> arg</dt> 
<dd>Length of the alignment anchor (or initial seed) [Default: set by the selected alignment mode]</dd> 
<dt><b>--error-interval</b> arg</dt> 
<dd>The interval to tolerate more errors during alignment (low=accurate; great=fast). [Default: 'anchor-length'/2]</dd> 
<dt><b>--seeding-interval</b> arg</dt> 
<dd>The interval to create new seeds (low=accurate; great=fast). [Default: 'anchor-length'/2]</dd> 
<dt><b>--max-softclip-length</b> arg</dt> 
<dd>The maximum length of a front softclip when creating new seeds. In contrast to <b>--max-softclip-ratio</b>, this parameter may have effects on runtime and mapping accuracy. [Default: 'readlength/2]</dd> 
<dt><b>--barcode-errors</b> arg</dt> 
<dd>The number of errors that are tolerated for the barcode segments. A single value can be provided to be applied for all barcode segments. Alternatively, the value can be set for each segment individually. [Default: 1]</dd> 
<dt>Example:</dt> 
<dd><b>--barcode-errors</b> 2 [2 errors for all barcode segments]</dd>
<dd><b>--barcode-errors</b> 2,1 [2 errors for the first, 1 error for the second segment]</dd></dl>
<dl> 
<dt><b>--align-undetermined-barcodes</b></dt> 
<dd>Align all barcodes. Reads with a barcode that don't match one of the barcodes specified with '--barcodes' will be reported as undetermined. [Default: false]</dd> 
<dt><b>--min-basecall-quality</b> arg</dt> 
<dd>Minimum basecall quality for a nucleotide to be considered as a match [Default: 1 (everything but N-calls)]</dd> 
<dt><b>--keep-invalid-sequences</b></dt> 
<dd>Keep sequences of invalid reads, i.e. with unconsidered barcode or filtered by the sequencer. This option must be activated to report unmapped reads. [Default: false]</dd>
</dl> <h3>SCORING OPTIONS:</h3>
<dl> 
<dt><b>-s</b> [ <b>--min-as</b> ] arg</dt> 
<dd>Minimum alignment score. [Default: Set automatically based on the alignment mode and match/mismatch scores]</dd> 
<dt><b>--match-score</b> arg</dt> 
<dd>Score for a match. [Default: 0]</dd> 
<dt><b>--mismatch-penalty</b> arg</dt> 
<dd>Penalty for a mismatch. [Default: 6]</dd> 
<dt><b>--insertion-opening-penalty</b> arg</dt> 
<dd>Penalty for insertion opening. [Default: 5]</dd> 
<dt><b>--insertion-extension-penalty</b> arg Penalty for insertion extension. [Default: 3]</dt> 
 
<dt><b>--deletion-opening-penalty</b> arg</dt> 
<dd>Penalty for deletion opening. [Default: 5]</dd> 
<dt><b>--deletion-extension-penalty</b> arg</dt> 
<dd>Penalty for deletion extension. [Default: 3]</dd> 
<dt><b>--max-gap-length</b> arg</dt> 
<dd>Maximal permitted consecutive gap length. Increasing this parameter may lead to highly increased runtime! [Default: 3]</dd> 
<dt><b>--softclip-opening-penalty</b> arg</dt> 
<dd>Penalty for softclip opening (only relevant during output). [Default: 'mismatch-penalty']</dd> 
<dt><b>--softclip-extension-penalty</b> arg</dt> 
<dd>Penalty for softclip extension (only relevant during output). [Default: 'mismatch-penalty'/'anchor-length']</dd>
</dl> <h3>TECHNICAL OPTIONS:</h3>
<dl> 
<dt><b>--temp-dir</b> arg</dt> 
<dd>Temporary directory to store the alignment files and hilive_config.ini. [Default: ./temp]</dd> 
<dt><b>-k</b> [ <b>--keep-files</b> ] arg</dt> 
<dd>Keep intermediate alignment files for these cycles. The last cycle is always kept. [Default: Keep files of output cycles]</dd> 
<dt>Further Explanations:</dt> 
<dd>HiLive comes with a separated executable 'hilive-out'. This executable can be used to produce alignment files in SAM or BAM format from existing temporary files. Thus, output can only be created for cycles for that keeping the temporary alignment files is activated. Temporary alignment files are also needed if an interrupted run is continued with the '--continue' parameter.</dd> 
<dt><b>-K</b> [ <b>--keep-all-files</b> ]</dt> 
<dd>Keep all intermediate alignment files. This option may lead to huge disk space requirements. [Default: false]</dd> 
<dt><b>--block-size</b> arg</dt> 
<dd>Block size for the alignment input/output stream in Bytes. Append 'K' or 'M' to specify in Kilobytes or Megabytes, respectively. [Default: 64M]</dd> 
<dt>Example:</dt> 
<dd><b>--block-size</b> 1024 [1024 bytes] <b>--block-size</b> 64K [64 Kilobytes] <b>--block-size</b> 64M [64 Megabytes]</dd> 
<dt><b>--compression</b> arg</dt> 
<dd>Compression of temporary alignment files. [Default: LZ4] 0: no compression. 1: Deflate (smaller). 2: LZ4 (faster).</dd> 
<dt><b>-n</b> [ <b>--num-threads</b> ] arg</dt> 
<dd>Number of threads to spawn (including output threads). [Default: 1]</dd> 
<dt><b>-N</b> [ <b>--num-out-threads</b> ] arg</dt> 
<dd>Maximum number of threads to use for output. More threads may be used for output automatically if threads are idle. [Default: 'num-threads'/2]</dd>
</dl> <h2>EXAMPLE</h2>
<p>hilive <b>--bcl-dir</b> ./BaseCalls <b>--index</b> ./reference/hg19 <b>--reads</b> 101R</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
