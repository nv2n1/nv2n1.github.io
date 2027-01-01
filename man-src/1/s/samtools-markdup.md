---
title: "samtools-markdup(1)"
name: "samtools-markdup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-markdup/"
description: "samtools-markdup – mark duplicate alignments in a coordinate sorted file"
---

<p>samtools-markdup – mark duplicate alignments in a coordinate sorted file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools markdup [-l length] [-r] [-T] [-S] [-s] [-f file] [--json] [-d distance] [-c] [-t] [---duplicate-count] [-m] [--mode] [--include-fails] [--no-PG] [-u] [--no-multi-dup] [--read-coords] [--coords-order] [--barcode-tag] [--barcode-name] [--barcode-rgx] [--use-read-groups] in.algsort.bam out.bam</code></pre><h2>DESCRIPTION</h2>
<p>Mark duplicate alignments from a coordinate sorted file that has been run through <b>samtools fixmate</b> with the <b>-m</b> option. This program relies on the MC and ms tags that fixmate provides.</p>
<p>Duplicates are found by using the alignment data for each read (and its mate for paired reads). Position and orientation (which strand it aligns against and in what direction) are used to to compare the reads against one another. If two (or more) reads have the same values then the one with the highest base qualities is held to be the original and the others are the duplicates.</p>
<p>It should be noted that <b>samtools markdup</b> looks for duplication first and then classifies the type of duplication afterwards. If your process does not care whether duplication is PCR or optical then it is faster if you do not use the optical duplicate option.</p>
<p>Duplicates are marked by setting the alignment's DUP flag.</p>
<p>For more details please see:</p>
<p>&lt;http://www.htslib.org/algorithms/duplicate.html&gt;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l </b><i>INT</i></dt> 
<dd>Expected maximum read length of <i>INT</i> bases. [300]</dd> 
<dt><b>-r</b></dt> 
<dd>Remove duplicate reads.</dd> 
<dt><b>-T </b><i>PREFIX</i></dt> 
<dd>Write temporary files to <i>PREFIX</i><b>.</b><i>samtools</i><b>.</b><i>nnnn</i><b>.</b><i>mmmm</i><b>.</b><i>tmp</i></dd> 
<dt><b>-S</b></dt> 
<dd>Mark supplementary reads of duplicates as duplicates.</dd> 
<dt><b>-s</b></dt> 
<dd>Print some basic stats. See STATISTICS.</dd> 
<dt><b>-f </b><i>file</i></dt> 
<dd>Write stats to named file.</dd> 
<dt><b>--json</b></dt> 
<dd>Output stats in JSON format.</dd> 
<dt><b>-d </b><i>distance</i></dt> 
<dd>The optical duplicate distance. Suggested settings of 100 for HiSeq style platforms or about 2500 for NovaSeq ones. Default is 0 to not look for optical duplicates. When set, duplicate reads are tagged with <b>dt:Z:SQ</b> for optical duplicates and <b>dt:Z:LB</b> otherwise. Calculation of distance depends on coordinate data embedded in the read names produced by the Illumina sequencing machines. Optical duplicate detection will not work on non standard names without the use of <b>--read-coords</b>.</dd> 
<dt><b>-c</b></dt> 
<dd>Clear previous duplicate settings and tags.</dd> 
<dt><b>-t</b></dt> 
<dd>Mark duplicates with the name of the original in a <b>do</b> tag.</dd> 
<dt><b>--duplicate-count</b></dt> 
<dd>Record the original primary read duplication count (including itself) in a <b>dc</b> tag.</dd> 
<dt><b>-m, --mode </b><i>TYPE</i></dt> 
<dd>Duplicate decision method for paired reads. Values are <b>t</b> or <b>s</b>. Mode <b>t</b> measures positions based on template start/end (default). Mode <b>s</b> measures positions based on sequence start. While the two methods identify mostly the same reads as duplicates, mode <b>s</b> tends to return more results. Unpaired reads are treated identically by both modes.</dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed SAM, BAM or CRAM.</dd> 
<dt><b>--include-fails</b></dt> 
<dd>Include quality checked failed reads.</dd> 
<dt><b>--no-multi-dup</b></dt> 
<dd>Stop checking duplicates of duplicates for correctness. While still marking reads as duplicates further checks to make sure all optical duplicates are found are not carried out. Also operates on <b>-t</b> tagging where reads may tagged with a better quality read but not necessarily the best one. Using this option can speed up duplicate marking when there are a great many duplicates for each original read.</dd> 
<dt><b>--read-coords </b><i>REGEX</i></dt> 
<dd>This takes a POSIX regular expression for at least x and y to be used in optical duplicate marking It can also include another part of the read name to test for equality, eg lane:tile elements. Elements wanted are captured with parentheses. Examples below.</dd> 
<dt><b>--coords-order </b><i>ORDER</i></dt> 
<dd>The order of the elements captured in the regular expression. Default is txy where t is a part of the read name selected for string comparison and x/y the coordinates used for optical duplicate detection. Valid orders are: txy, tyx, xyt, yxt, xty, ytx, xy and yx.</dd> 
<dt><b>--barcode-tag </b><i>TAG</i></dt> 
<dd>Duplicates must now also match the barcode tag.</dd> 
<dt><b>--barcode-name</b></dt> 
<dd>Use the UMI/barcode embedded in the read name (eigth colon delimited part).</dd> 
<dt><b>--barcode-rgx </b><i>REGEX</i></dt> 
<dd>Regex for barcode in the readname (alternative to --barcode-name).</dd> 
<dt><b>--use-read-groups</b></dt> 
<dd>The @RG tags must now also match to be a duplicate.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a PG line to the output file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>STATISTICS</h2>
<p>Entries are: <br/> <b>COMMAND</b>: the command line. <br/> <b>READ</b>: number of reads read in. <br/> <b>WRITTEN</b>: reads written out. <br/> <b>EXCLUDED</b>: reads ignored. See below. <br/> <b>EXAMINED</b>: reads examined for duplication. <br/> <b>PAIRED</b>: reads that are part of a pair. <br/> <b>SINGLE</b>: reads that are not part of a pair. <br/> <b>DUPLICATE PAIR</b>: reads in a duplicate pair. <br/> <b>DUPLICATE SINGLE</b>: single read duplicates. <br/> <b>DUPLICATE PAIR OPTICAL</b>: optical duplicate paired reads. <br/> <b>DUPLICATE SINGLE OPTICAL</b>: optical duplicate single reads. <br/> <b>DUPLICATE NON PRIMARY</b>: supplementary/secondary duplicate reads. <br/> <b>DUPLICATE NON PRIMARY OPTICAL</b>: supplementary/secondary optical duplicate reads. <br/> <b>DUPLICATE PRIMARY TOTAL</b>: number of primary duplicate reads. <br/> <b>DUPLICATE TOTAL</b>: total number of duplicate reads. <br/> <b>ESTIMATED LIBRARY SIZE</b>: estimate of the number of unique fragments in the sequencing library.</p>

<p>Estimated library size makes various assumptions e.g. the library consists of unique fragments that are randomly selected (with replacement) with equal probability. This is unlikely to be true in practice. However it can provide a useful guide into how many unique read pairs are likely to be available. In particular it can be used to determine how much more data might be obtained by further sequencing of the library.</p>
<p>Excluded reads are those marked as secondary, supplementary or unmapped. By default QC failed reads are also excluded but can be included as an option. Excluded reads are not used for calculating duplicates. They can optionally be marked as duplicates if they have a primary that is also a duplicate.</p> <h2>EXAMPLES</h2>
<p>This first collate command can be omitted if the file is already name ordered or collated:</p>

<pre>samtools collate -o namecollate.bam example.bam
</pre>
<p>Add ms and MC tags for markdup to use later:</p>

<pre>samtools fixmate -m namecollate.bam fixmate.bam
</pre>
<p>Markdup needs position order:</p>

<pre>samtools sort -o positionsort.bam fixmate.bam
</pre>
<p>Finally mark duplicates:</p>

<pre>samtools markdup positionsort.bam markdup.bam
</pre>
<p>Typically the fixmate step would be applied immediately after sequence alignment and the markdup step after sorting by chromosome and position. Thus no <i>additional</i> sort steps are normally needed.</p>
<p>To use the regex to obtain coordinates from reads, two or three values have to be captured. To mimic the normal behaviour and match a read name of the format <i>machine:run:flowcell:lane:tile:x:y</i> use:</p>

<pre>--read-coords '([!-9;-?A-~]+:[0-9]+:[0-9]+:[0-9]+:[0-9]+):([0-9]+):([0-9]+)'
--coords-order txy
</pre>
<p>To match only the coordinates of <i>x:y:randomstuff</i> use:</p>

<pre>--read-coords '^([[:digit:]]+):([[:digit:]]+)'
--coords-order xy
</pre>
<p>To use a barcode from the read name matching the Illumina example of <i>NDX550136:7:H2MTNBDXX:1:13302:3141:10799:AAGGATG+TCGGAGA</i> use:</p>

<pre>--barcode-rgx '[0-9A-Za-z]+:[0-9]+:[0-9A-Za-z]+:[0-9]+:[0-9]+:[0-9]+:[0-9]+:([!-?A-~]+)'
</pre>
<p>It is possible that complex regular expressions may slow the running of the program. It would be best to keep them simple.</p>
 <h2>AUTHOR</h2>
<p>Written by Andrew Whitwham from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-sort</i>(1), <i>samtools-collate</i>(1), <i>samtools-fixmate</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
