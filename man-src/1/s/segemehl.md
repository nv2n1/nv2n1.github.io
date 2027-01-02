---
title: "segemehl(1)"
name: "segemehl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-segemehl/"
description: "segemehl – Heuristic mapping of short sequences"
---

<p>segemehl – Heuristic mapping of short sequences</p> <h2>SYNOPSIS</h2>
<pre><code>segemehl [-besVOc] -d &lt;file&gt; [&lt;file&gt;] [-q &lt;file&gt;] [-p &lt;file&gt;] [-i &lt;file&gt;] [-j &lt;file&gt;] [-x &lt;file&gt;] [-y &lt;file&gt;] [-G &lt;file&gt;] [-g &lt;string&gt;] [-t &lt;n&gt;] [-o &lt;string&gt;] [-u &lt;file&gt;] [-B &lt;string&gt;] [-F &lt;n&gt;] [-S [&lt;basename&gt;]] [-A &lt;n&gt;] [-D &lt;n&gt;] [-E &lt;double&gt;] [-H] [-m &lt;n&gt;] [-Z &lt;n&gt;] [-W &lt;n&gt;] [-U &lt;n&gt;] [-l &lt;f&gt;] [-w &lt;double&gt;] [-X &lt;n&gt;] [-J &lt;n&gt;] [-I &lt;n&gt;] [-M &lt;n&gt;] [-n &lt;n&gt;] [-r &lt;n&gt;] [--skipidcheck] [--showalign] [--nohead]</code></pre><h2>DESCRIPTION</h2>
<p>Segemehl is a software to map short sequencer reads to reference genomes. Segemehl implements a matching strategy based on enhanced suffix arrays (ESA). Segemehl accepts fasta and fastq queries (gzipâ€™ed and bgzip'ed). In addition to the alignment of reads from standard DNA- and RNA-seq protocols, it also allows the mapping of bisulfite converted reads (Lister and Cokus) and implements a split read mapping strategy. The output of segemehl is a SAM or BAM formatted alignment file. In the case of split-read mapping, additional BED files are written to the disc. These BED files may be summarized with the postprocessing tool haarz. In the case of the alignment of bisulfite converted reads, raw methylation rates may also be called with haarz.</p>
<p>In brief, for each suffix of a read, segemehl aims to find the best-scoring seed. Seeds might contain insertions, deletions, and mismatches (differences). The number of differences allowed within a single seed is user-controlled and is crucial for the runtime of the program. Subsequently, seeds that undercut the user-defined E-value are passed on to an exact semi-global alignment procedure. Finally, reads with a minimum accuracy of percent are reported to the user.</p> <h2>OPTIONS</h2> <h3>INPUT</h3>
<dl> 
<dt><b>-d</b>, <b>--database</b> &lt;file&gt; [&lt;file&gt;]</dt> 
<dd>list of path/filename(s) of fasta database sequence(s)</dd> 
<dt><b>-q</b>, <b>--query</b> &lt;file&gt;</dt> 
<dd>path/filename of query sequences (default:none)</dd> 
<dt><b>-p</b>, <b>--mate</b> &lt;file&gt;</dt> 
<dd>path/filename of mate pair sequences (default:none)</dd> 
<dt><b>-i</b>, <b>--index</b> &lt;file&gt;</dt> 
<dd>path/filename of db index (default:none)</dd> 
<dt><b>-j</b>, <b>--index2</b> &lt;file&gt;</dt> 
<dd>path/filename of second db index (default:none)</dd> 
<dt><b>-x</b>, <b>--generate</b> &lt;file&gt;</dt> 
<dd>generate db index and store to disk (default:none)</dd> 
<dt><b>-y</b>, <b>--generate2</b> &lt;file&gt;</dt> 
<dd>generate second db index and store to disk (default:none)</dd> 
<dt><b>-G</b>, <b>--readgroupfile</b> &lt;file&gt;</dt> 
<dd>filename to read @RG header (default:none)</dd> 
<dt><b>-g</b>, <b>--readgroupid</b> &lt;string&gt;</dt> 
<dd>read group id (default:none)</dd> 
<dt><b>-t</b>, <b>--threads</b> &lt;n&gt;</dt> 
<dd>start &lt;n&gt; threads (default:1)</dd>
</dl> <h3>OUTPUT</h3>
<dl> 
<dt><b>-o</b>, <b>--outfile</b> &lt;string&gt;</dt> 
<dd>outputfile (default:none)</dd> 
<dt><b>-b</b>, <b>--bamabafixoida</b></dt> 
<dd>generate a bam output (<b>-o</b> &lt;filename&gt; required)</dd> 
<dt><b>-u</b>, <b>--nomatchfilename</b> &lt;file&gt;</dt> 
<dd>filename for unmatched reads (default:none)</dd> 
<dt><b>-e</b>, <b>--briefcigar</b></dt> 
<dd>brief cigar string (M vs X and =)</dd> 
<dt><b>-s</b>, <b>--progressbar</b></dt> 
<dd>show a progress bar</dd> 
<dt><b>-B</b>, <b>--filebins</b> &lt;string&gt;</dt> 
<dd>file bins with basename &lt;string&gt; for easier data handling (default:none)</dd> 
<dt><b>-V</b>, <b>--MEOP</b></dt> 
<dd>output MEOP field for easier variance calling in SAM (XE:Z:)</dd>
</dl> <h3>ALIGNMENT</h3>
<dl> 
<dt><b>-F</b>, <b>--bisulfite</b> &lt;n&gt;</dt> 
<dd>bisulfite aln with methylC-seq/Lister et al. (=1) or bs-seq/Cokus et al. protocol (=2) (default:0)</dd> 
<dt><b>-S</b>, <b>--splits</b> [&lt;basename&gt;]</dt> 
<dd>detect split/spliced reads. (default:none)</dd> 
<dt><b>-A</b>, <b>--accuracy</b> &lt;n&gt;</dt> 
<dd>min percentage of matches per read in semi-global alignment (default:90)</dd> 
<dt><b>-D</b>, <b>--differences</b> &lt;n&gt;</dt> 
<dd>search seeds initially with &lt;n&gt; differences (default:1)</dd> 
<dt><b>-E</b>, <b>--evalue</b> &lt;double&gt;</dt> 
<dd>max evalue (default:5.000000)</dd> 
<dt><b>-H</b>, <b>--hitstrategy</b></dt> 
<dd>report only best scoring hits (=1) or all (=0) (default:1)</dd> 
<dt><b>-m</b>, <b>--minsize</b> &lt;n&gt;</dt> 
<dd>minimum length of queries (default:12)</dd> 
<dt><b>-Z</b>, <b>--minfraglen</b> &lt;n&gt;</dt> 
<dd>min length of a spliced fragment (default:20)</dd> 
<dt><b>-W</b>, <b>--minsplicecover</b> &lt;n&gt;</dt> 
<dd>min coverage for spliced transcripts (default:80)</dd> 
<dt><b>-U</b>, <b>--minfragscore</b> &lt;n&gt;</dt> 
<dd>min score of a spliced fragment (default:18)</dd> 
<dt><b>-l</b>, <b>--splicescorescale</b> &lt;f&gt;</dt> 
<dd>report spliced alignment with score s only if &lt;f&gt;*s is larger than next best spliced alignment (default:0.900000)</dd> 
<dt><b>-w</b>, <b>--maxsplitevalue</b> &lt;double&gt;</dt> 
<dd>max evalue for splits (default:50.000000)</dd>
</dl> <h3>SPECIAL</h3>
<dl> 
<dt><b>-X</b>, <b>--dropoff</b> &lt;n&gt;</dt> 
<dd>dropoff parameter for extension (default:8)</dd> 
<dt><b>-J</b>, <b>--jump</b> &lt;n&gt;</dt> 
<dd>search seeds with jump size &lt;n&gt; (0=automatic) (default:0)</dd> 
<dt><b>-O</b>, <b>--order</b></dt> 
<dd>sorts the output by chromsome and position (might take a while!)</dd> 
<dt><b>-I</b>, <b>--maxpairinsertsize</b> &lt;n&gt;</dt> 
<dd>maximum size of the inserts (paired end) in case of multiple hits (default:200000)</dd> 
<dt><b>-M</b>, <b>--maxinterval</b> &lt;n&gt;</dt> 
<dd>maximum width of a suffix array interval, i.e. a query seed will be omitted if it matches more than &lt;n&gt; times (default:100)</dd> 
<dt><b>-c</b>, <b>--checkidx</b></dt> 
<dd>check index</dd> 
<dt><b>-n</b>, <b>--extensionpenalty</b> &lt;n&gt;</dt> 
<dd>penalty for a mismatch during extension (default:4)</dd> 
<dt><b>-r</b>, <b>--maxout</b> &lt;n&gt;</dt> 
<dd>maximum number of alignments that will be reported. If set to zero, all alignments will be reported (default:0)</dd> 
<dt><b>--skipidcheck</b></dt> 
<dd>do not check whether the fastq ids of mates / paired ends match. Instead, the first mate (<b>-q</b>) will be used for output only.</dd> 
<dt><b>--showalign</b></dt> 
<dd>show alignments</dd> 
<dt><b>--nohead</b></dt> 
<dd>do not output header</dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to steve@bioinf.uni-leipzig.de</p> <h2>SEE ALSO</h2>
<p>http://www.bioinf.uni-leipzig.de/Software/segemehl/</p> <h2>REFERENCES</h2>
<dl> 
 
<dd>2008 Bioinformatik Leipzig</dd> 
 
<dd>2018 Leibniz Institute on Aging (FLI)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
