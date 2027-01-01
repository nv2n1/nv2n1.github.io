---
title: "samtools-checksum(1)"
name: "samtools-checksum"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-checksum/"
description: "samtools-checksum – produces checksums of SAM / BAM / CRAM content"
---

<p>samtools-checksum – produces checksums of SAM / BAM / CRAM content</p> <h2>SYNOPSIS</h2>
<pre><code>samtools checksum [options] in.sam|in.bam|in.cram|in.fastq [ ... ]
samtools checksum -m [options] in.checksum [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>With no options, this produces an order agnostic checksum of sequence, quality, read-name and barcode related aux data in a SAM, BAM, CRAM or FASTQ file. The CRC32 checksum is used, combined together in a multiplicative prime field of size (2&lt;&lt;31)-1.</p>
<p>The purpose of this mode is to validate that no data has been lost in data processing through the various steps of alignment, sorting and processing. Only primary alignments are recorded and the checksums computed are order agnostic so the same checksums are produced in name collated or position sorted output files.</p>
<p>One set of checksums is produced per read-group as well as a combined file, plus a set for records that have no read-group assigned. This allows for validation of merging multiple runs and splitting pools by their read-group. The checksums are also reported for QC-pass only and QC-fail only (indicated by the QCFAIL BAM flag), so checksums of data identified and removed as contamination can also be tracked.</p>
<p>All of the above are compatible with Biobambam2's bamseqchksum tool, which was the inspiration for this samtools command. The <b>-B</b> option further enhances compatibility by using the same output format, although it limits the functionality to the order agnostic checksums and fewer types validated.</p>
<p>The <b>-m</b> or <b>--merge</b> option can be used to merge previously generated checksums. The input filenames are checksum outputs from this tool (via shell redirection or the <b>-o</b>) option. The intended use of this is to validate no data is lost or corruption during file merging of read-group specific files, by algorithmically computing the expected checksum output.</p>
<p>Additionally <b>checksum</b> can track other columns including BAM flags, mapping information (MAPQ and CIGAR), pair information (RNEXT, PNEXT and TLEN), as well as a wider list of tags.</p>
<p>With the <b>-O</b> option the checksums become record order specific. Combined together with the <b>-a</b> option this can be used to validate SAM, BAM and CRAM format conversions. The CRCs per record are XORed with a record counter for the Nth record per read group. See the detailed description below for single <b>-O</b> vs double and the implications on reordering between read-groups.</p>
<p>When performing such validation, it is also useful to enable data sanitisation first, as CRAM can fix up certain types of inconsistencies including common issues such as MAPQ and CIGAR strings for unaligned data.</p>
 <h2>OUTPUT</h2>
<p>The output format consists of a machine readable table of checksums and human readable text starting with a &quot;#&quot; character.</p>
<p>For compatibility with bamseqchksum the data is CRCed in specific orders before combining together to form a checksum column. The last column reported is then the combination of all checksums in that row, permitting easy comparison by looking at a single value.</p>
<p>The columns reported are as follows.</p>
 <dl> 
<dt><b>Group</b></dt> 
<dd>The read group name. There is always an &quot;all&quot; group which represents all records. This is followed by one checksum set per read-group found in the file.  </dd> 
<dt><b>QC</b></dt> 
<dd>This is either &quot;all&quot; or &quot;pass&quot;. &quot;Pass&quot; refers to records that do not have the QCFAIL BAM flag specified.  </dd> 
<dt><b>flag+seq</b></dt> 
<dd>The checksum of SAM FLAG + SEQ fields  </dd> 
<dt><b>+name</b></dt> 
<dd>The checksum of SAM QNAME + FLAG + SEQ fields  </dd> 
<dt><b>+qual</b></dt> 
<dd>The checksum of SAM FLAG + SEQ + QUAL fields  </dd> 
<dt><b>+aux</b></dt> 
<dd>The checksum of SAM FLAG + SEQ + selected auxiliary fields  </dd> 
<dt><b>+chr/pos</b></dt> 
<dd>The checksum of SAM FLAG + SEQ + RNAME (chromosome) + POSition fields  </dd> 
<dt><b>+mate</b></dt> 
<dd>The checksum of SAM FLAG + SEQ + RNEXT + PNEXT + ISIZE fields.  </dd> 
<dt><b>combined</b></dt> 
<dd>The combined checksum of all columns prior to this column. The first row will be for all alignments, so the combined checksum on the first row may be used as a whole file combined checksum.</dd>
</dl> <p>An example output can be seen below.</p>

<pre># Checksum for file: NA12892.chrom20.ILLUMINA.bwa.CEU.high_coverage.bam
# Aux tags:          BC,FI,QT,RT,TC
# BAM flags:         PAIRED,READ1,READ2
# Group    QC        count  flag+seq  +name     +qual     +aux      combined
all        all    42890086  71169bbb  633fd9f7  2a2e693f  71169bbb  09d03ed4
SRR010946  all      262249  2957df86  3b6dcbc9  66be71f7  2957df86  58e89c25
SRR002165  all       97846  47ff17e0  6ff8fc7b  58366bf5  47ff17e0  796eecb0
[...cut...]
</pre>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-@ </b><i>COUNT</i></dt> 
<dd>Uses <i>COUNT</i> compute threads in decoding the file. Typically this does not gain much speed beyond 2 or 3. The default is to use a single thread.  </dd> 
<dt><b>-B</b>, <b>--bamseqchksum</b></dt> 
<dd>Produces a report compatible with biobambam2's bamseqchksum default output. Note this is only expected to work if no other format options have been enabled. Specifically the header line is not updated to reflect additional columns if requested. <p>Bamseqchksum has more output modes and many alternative checksums. We only support the default CRC32 method.</p>  </dd> 
<dt><b>-F </b><i>FLAG</i><b>, --exclude-flags </b><i>FLAG</i></dt> 
<dd>Specifies which alignment <i>FLAGs</i> to filter out. This defaults to secondary and supplementary alignments (0x900) as these can be duplicates of the primary alignment. This ensures the same number of records are checksummed in unaligned and aligned files.  </dd> 
<dt><b>-f </b><i>FLAG</i><b>, --require-flags </b><i>FLAG</i></dt> 
<dd>A list of <i>FLAGs</i> that are required. Defaults to zero. An example use of this may be to checksum QCFAIL only.  </dd> 
<dt><b>-b </b><i>FLAG</i><b>, --flag-mask </b><i>FLAG</i></dt> 
<dd>The BAM <i>FLAG</i> is masked first before checksumming. The unaligned flags will contain data about the sequencing run - whether it is paired in sequencing and if so whether this is READ1 or READ2. These flags will not change post-alignment and so everything except these three are masked out. <i>FLAG</i> defaults to PAIRED,READ1,READ2 (0xc1).  </dd> 
<dt><b>-c</b>, <b>--no-rev-comp</b></dt> 
<dd>By default the sequence and quality strings are reverse complemented before checksumming, so unaligned data does not affect the checksums. This option disables this and checksums as-is.  </dd> 
<dt><b>-t </b><i>STR</i><b>, --tags </b><i>STR</i></dt> 
<dd>Specifies a comma-separated list of aux tags to checksum. These are concatenated together in their canonical BAM encoding in the order listed in <i>STR</i>, prior to computing the checksums. <p>If <i>STR</i> begins with &quot;*&quot; then all tags are used. This can then be followed by a comma separated list of tags to exclude. For example &quot;*,MD,NM&quot; is all tags except MD and NM. In this mode, the tags are combined in alphanumeric order.</p> <p>The default value is &quot;BC,FI,QT,RT,TC&quot;.</p>  </dd> 
<dt><b>-O</b>, <b>--in-order</b></dt> 
<dd> <p>By default the CRCs are combined in a multiplicative field that is order agnostic, as multiplication is an associative operation. This option XORs the CRC with the a number indicating the Nth record number for this grouping prior to the multiply step, making the final multiplicative checksum dependent on the order of the input data.</p> <p>For the &quot;all&quot; row the count is taken from the Nth record in the read-group associated with this record (or the &quot;-&quot; row for read-group-less data). This ensures that the checksums can be subsequently merged together algorithmically using the <b>-m</b> option, but it does mean there is no validation of record swaps between read-groups. Note however due to the way ties are resolved, when running <b>samtools merge out.bam rg1.bam rg2.bam</b> we may get different orderings if we merged the two files in the opposite order. This can happen when two read-groups have alignments at the same position with the same BAM flags. Hence if we wish to check a <b>samtools split</b> followed by <b>samtools merge</b> round trip works then this counter per readgroup is a benefit.</p> <p>However, if absolute ordering needs to be validated regardless of read-groups, specifying the <b>-O</b> option twice will compute the &quot;all&quot; row by combining the CRC with the Nth record in the file rather than the Nth record in its readgroup. This output can no longer can merged using <b>checksum -m</b>.</p>  </dd> 
<dt><b>-P</b>, <b>--check-pos</b></dt> 
<dd>Adds a column to the output with combined chromosome and position checksums. This also incorporates the flag/sequence CRC.  </dd> 
<dt><b>-C</b>, <b>--check-cigar</b></dt> 
<dd>Adds a column to the output with combined mapping quality and CIGAR checksums. This also incorporates the flag/sequence CRC.  </dd> 
<dt><b>-M</b>, <b>--check-mate</b></dt> 
<dd>Adds a column to the output with combined mate reference, mate position and template length checksums. This also incorporates the flag/sequence CRC.  </dd> 
<dt><b>-b </b><i>FLAGS</i><b>, --sanitize </b><i>FLAGS</i></dt> 
<dd>Perform data sanitization prior to checksumming. This is off by default. See samtools view for the <i>FLAG</i> terms accepted.  </dd> 
<dt><b>-N </b><i>COUNT</i><b>, --count </b><i>COUNT</i></dt> 
<dd>Limits the checksumming to the first <i>COUNT</i> records from the file.  </dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Checksum all data. This is equivalent to <b>-PCMOc -b 0xfff -f0 -F0</b> <b>-z all,cigarx -t *,cF,MD,NM</b>. It is useful for validating round-trips between file formats, such as BAM to CRAM.  </dd> 
<dt><b>-T</b>, <b>--tabs</b></dt> 
<dd>Use tabs for separating columns instead of aligned spaces.  </dd> 
<dt><b>-q</b>, <b>--show-qc</b></dt> 
<dd>Also show QC pass and fail rows per read-group. These are based on the QCFAIL BAM flag.  </dd> 
<dt><b>-o </b><i>FILE</i><b>, --output </b><i>FILE</i></dt> 
<dd>Output checksum report to <i>FILE</i> instead of stdout.  </dd> 
<dt><b>-m </b><i>FILE</i><b>, --merge </b><i>FILE</i><b>...</b></dt> 
<dd>Merge checksum outputs produced by the <b>-o</b> option. This can be used to simulate or validate the effect of computing checksum on the output of a <b>samtools merge</b> command. <p>The columns to report are read from the &quot;# Group&quot; line. The rows to report are still governed by the <b>-q</b>, <b>-v</b> and <b>-T</b> options so this can also be used for reformatting of a single file.</p> <p>Note the &quot;all&quot; row merging cannot be done when the two levels of order-specific checksums (<b>-OO</b>) has been used.</p>  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity. At level 1 or higher this also shows rows that have zero count values, which can aid machine parsing.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>o</dt> 
<dd>To check that an aligned and position sorted file contains the same data as the pre-alignment FASTQ:  <pre>samtools checksum -q pos-aln.bam
samtools import -u -1 rg1.fastq.gz -2 rg2.fastq.gz | samtools checksum -q
    </pre>  <p>The output for this consists of some human readable comments starting with &quot;#&quot; and a series of checksum lines per read-group and QC status.</p>   <pre># Checksum for file: SRR554369.P_aeruginosa.cram
# Aux tags:          BC,FI,QT,RT,TC
# BAM flags:         PAIRED,READ1,READ2
# Group    QC        count  flag+seq  +name     +qual     +aux      combined
all        all     3315742  4a812bf2  22d15cfe  507f0f57  4a812bf2  035e2f5b
all        pass    3315742  4a812bf2  22d15cfe  507f0f57  4a812bf2  035e2f5b
    </pre>  <p>Note as no barcode tags exist, the &quot;+aux&quot; column is the same as the &quot;flag+seq&quot; column it is based upon.</p>  </dd> 
<dt>o</dt> 
<dd>To check round-tripping from BAM to CRAM and back again we can convert the BAM to CRAM and then run the checksum on the CRAM file. This does not need explicitly converting back to BAM as htslib will decode the CRAM and convert it back to the same in-memory representation that is utilised in BAM.   <pre>samtools checksum -a 9827_2#49.1m.bam
[...cut...]
samtools view -@8 -C -T $HREF 9827_2#49.1m.bam | samtools checksum -a
# Checksum for file: -
# Aux tags:          *,cF,MD,NM
# BAM flags:         PAIRED,PROPER_PAIR,UNMAP,MUNMAP,REVERSE,MREVERSE,READ1,READ2,SECONDARY,QCFAIL,DUP,SUPPLEMENTARY
# Group    QC        count  flag+seq  +name     +qual     +aux      +chr/pos  +cigar    +mate     combined
all        all       99890  066a0706  0805371d  5506e19f  6b0eec58  60e2347c  09a2c3ba  347a3214  66c5e2de
1#49       all       99890  066a0706  0805371d  5506e19f  6b0eec58  60e2347c  09a2c3ba  347a3214  66c5e2de
    </pre>   </dd> 
<dt>o</dt> 
<dd>To validate that splitting a file by regroup retains all the data, we can compute checksums on the split BAMs and merge the checksum reports together to compare against the original unsplit file. (Note in the example below diff will report the filename changing, which is expected.)   <pre>samtools split -u /tmp/split/noRG.bam -f '/tmp/split/%!.%.' in.cram
samtools checksum -a in.cram -o in.chksum
s=$(for i in /tmp/split/*.bam;do echo &quot;&lt;(samtools checksum -a $i)&quot;;done)
eval samtools checksum -m $s -o split.chksum
diff in.chksum split.chksum
    </pre>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by James Bonfield from the Sanger Institute. <br/> Inspired by bamseqchksum, written by David Jackson of Sanger Institute and amended by German Tischler.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-view</i>(1),</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
