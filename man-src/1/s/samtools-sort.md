---
title: "samtools-sort(1)"
name: "samtools-sort"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-sort/"
description: "samtools-sort – sorts SAM/BAM/CRAM files"
---

<p>samtools-sort – sorts SAM/BAM/CRAM files</p> <h2>SYNOPSIS</h2>
<pre><code>samtools sort [options] [in.sam|in.bam|in.cram]</code></pre><h2>DESCRIPTION</h2>
<p>Sort alignments by leftmost coordinates, by read name when <b>-n</b> or <b>-N</b> are used, by tag contents with <b>-t</b>, or a minimiser-based collation order with <b>-M</b>. An appropriate <b>@HD SO</b> sort order header tag will be added or an existing one updated if necessary, along with the <b>@HD SS</b> sub-sort header tag where appropriate.</p>
<p>The sorted output is written to standard output by default, or to the specified file (<i>out.bam</i>) when <b>-o</b> is used. This command will also create temporary files <i>tmpprefix</i><b>.</b><i>%d</i><b>.bam</b> as needed when the entire alignment data cannot fit into memory (as controlled via the <b>-m</b> option).</p>
<p>Consider using <b>samtools collate</b> instead if you need name collated data without a full lexicographical sort.</p>
<p>Note that if the sorted output file is to be indexed with <b>samtools index</b>, the default coordinate sort must be used. Thus the <b>-n</b>, <b>-N</b> and <b>-t</b> options are incompatible with <b>samtools index</b>.</p>
<p>When sorting by minimiser (<b>-M</b>), the sort order for unplaced data is defined by the whole-read minimiser value and the offset into the read that this minimiser was observed. This produces small clusters (contig-like, but unaligned) and helps to improve compression with LZ algorithms. This can be improved by supplying a known reference to build a minimiser index (<b>-I</b> and <b>-w</b> options).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l </b><i>INT</i></dt> 
<dd>Set the desired compression level for the final output file, ranging from 0 (uncompressed) or 1 (fastest but minimal compression) to 9 (best compression but slowest to write), similarly to <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1)'s compression level setting.</dd>
<dd>If <b>-l</b> is not used, the default compression level will apply.</dd></dl>
<dl> 
<dt><b>-u </b></dt> 
<dd>Set the compression level to 0, for uncompressed output. This is a synonym for <b>-l 0</b>.</dd> 
<dt><b>-m </b><i>INT</i></dt> 
<dd>Approximately the maximum required memory per thread, specified either in bytes or with a <b>K</b>, <b>M</b>, or <b>G</b> suffix. [768 MiB]</dd>
<dd>To prevent sort from creating a huge number of temporary files, it enforces a minimum value of 1M for this setting.</dd></dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Sort by read names (i.e., the <b>QNAME</b> field) using an alpha-numeric ordering, rather than by chromosomal coordinates. The alpha-numeric or “natural” sort order detects runs of digits in the strings and sorts these numerically. Hence &quot;a7b&quot; appears before &quot;a12b&quot;. Note this is not suitable where hexadecimal values are in use. Sets the header sub-sort (<b>@HD SS</b>) tag to <b>queryname:natural</b>.</dd> 
<dt><b>-N</b></dt> 
<dd>Sort by read names (i.e., the <b>QNAME</b> field) using the lexicographical ordering, rather than by chromosomal coordinates. Unlike <b>-n</b> no detection of numeric components is used, instead relying purely on the ASCII value of each character. Hence &quot;x12&quot; comes before &quot;x7&quot; as &quot;1&quot; is before &quot;7&quot; in ASCII. This is a more appropriate name sort order where all digits in names are already zero-padded and/or hexadecimal values are being used. Sets the header sub-sort (<b>@HD SS</b>) tag to <b>queryname:lexicographical</b>.</dd> 
<dt><b>-t </b><i>TAG</i></dt> 
<dd>Sort first by the value in the alignment tag TAG, then by position or name (if also using <b>-n</b> or <b>-N</b>).</dd> 
<dt><b>-M </b></dt> 
<dd>Sort unmapped reads (those in chromosome &quot;*&quot;) by their sequence minimiser (Schleimer et al., 2003; Roberts et al., 2004), also reverse complementing as appropriate. This has the effect of collating some similar data together, improving the compressibility of the unmapped sequence. The minimiser kmer size is adjusted using the <b>-K</b> option. Note data compressed in this manner may need to be name collated prior to conversion back to fastq.</dd>
<dd>Mapped sequences are sorted by chromosome and position.</dd> 
 
<dd>Files with at least one aligned record (being placed at a position on a chromosome) use the sort order &quot;coordinate&quot; with a sub-sort of &quot;coordinate:minhash&quot;. Files entirely consisting of unaligned data use sort order &quot;unsorted&quot; with sub-sort &quot;unsorted:minhash&quot;.</dd></dl>
<dl> 
<dt><b>-R </b></dt> 
<dd>Do not use reverse strand with minimiser sort (only compatible with -M).</dd> 
<dt><b>-K </b><i>INT</i></dt> 
<dd>Sets the kmer size to be used in the <b>-M</b> option. [20]</dd> 
<dt><b>-I </b><i>FILE</i></dt> 
<dd>Build a minimiser index over <i>FILE</i>. The per-read minimisers produced by <b>-M</b> are no longer sorted by their numeric value, but by the reference coordinate this minimiser was found to come from (if found in the index). This further improves compression due to improved sequence similarity between sequences, albeit with a small CPU cost of building and querying the index. Specifying <b>-I</b> automatically implies <b>-M</b>.</dd> 
<dt><b>-w </b><i>INT</i></dt> 
<dd>Specifies the window size for building the minimiser index on the file specified in <b>-I</b>. This defaults to 100. It may be better to set this closer to 50 for short-read data sets (at a higher CPU and memory cost), or for more speed up to 1000 for long-read data sets.</dd> 
<dt><b>-H</b></dt> 
<dd>Squashes base homopolymers down to a single base pair before constructing the minimiser. This is useful for instruments where the primary source of error is in the length of homopolymer.</dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Write the final sorted output to <i>FILE</i>, rather than to standard output.</dd> 
<dt><b>-O </b><i>FORMAT</i></dt> 
<dd>Write the final output as <b>sam</b>, <b>bam</b>, or <b>cram</b>. <p>By default, samtools tries to select a format based on the <b>-o</b> filename extension; if output is to standard output or no format can be deduced, <b>bam</b> is selected.</p> </dd> 
<dt><b>-T </b><i>PREFIX</i></dt> 
<dd>Write temporary files to <i>PREFIX</i><b>.</b><i>nnnn</i><b>.bam,</b> or if the specified <i>PREFIX</i> is an existing directory, to <i>PREFIX</i><b>/samtools.</b><i>mmm</i><b>.</b><i>mmm</i><b>.tmp.</b><i>nnnn</i><b>.bam,</b> where <i>mmm</i> is unique to this invocation of the <b>sort</b> command.</dd>
<dd>By default, any temporary files are written alongside the output file, as <i>out.bam</i><b>.tmp.</b><i>nnnn</i><b>.bam,</b> or if output is to standard output, in the current directory as <b>samtools.</b><i>mmm</i><b>.</b><i>mmm</i><b>.tmp.</b><i>nnnn</i><b>.bam.</b></dd></dl>
<dl> 
<dt><b>-@ </b><i>INT</i></dt> 
<dd>Set number of sorting and compression threads. By default, operation is single-threaded.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>--template-coordinate</b></dt> 
<dd>Sorts by template-coordinate, whereby the sort order (@HD SO) is <b>unsorted</b>, the group order (GO) is <b>query</b>, and the sub-sort (SS) is <b>template-coordinate</b>.</dd>
</dl>
<p><b>Ordering Rules</b></p>
<p>The following rules are used for ordering records.</p>
<p>If option <b>-t</b> is in use, records are first sorted by the value of the given alignment tag, and then by position or name (if using <b>-n</b> or <b>-N</b>). For example, “-t RG” will make read group the primary sort key. The rules for ordering by tag are:</p>

<ul> <li>Records that do not have the tag are sorted before ones that do.</li> <li>If the types of the tags are different, they will be sorted so that single character tags (type A) come before array tags (type B), then string tags (types H and Z), then numeric tags (types f and i).</li> <li>Numeric tags (types f and i) are compared by value. Note that comparisons of floating-point values are subject to issues of rounding and precision.</li> <li>String tags (types H and Z) are compared based on the binary contents of the tag using the C <b><a href="/docs/linux/man/3-strcmp/">strcmp</a></b>(3) function.</li> <li>Character tags (type A) are compared by binary character value.</li> <li>No attempt is made to compare tags of other types — notably type B array values will not be compared.</li>
</ul>
<p>When the <b>-n</b> or <b>-N</b> option is present, records are sorted by name. Historically samtools has used a “natural” ordering — i.e. sections consisting of digits are compared numerically while all other sections are compared based on their binary representation. This means “a1” will come before “b1” and “a9” will come before “a10”. However this alpha-numeric sort can be confused by runs of hexadecimal digits. The newer <b>-N</b> option adds a simpler lexicographical based name collation which does not attempt any numeric comparisons and may be more appropriate for some data sets. Note care must be taken when using <b>samtools merge</b> to ensure all files are using the same collation order. Records with the same name will be ordered according to the values of the READ1 and READ2 flags (see <b>samtools flags</b>). When that flag is also equal, ties are resolved with primary alignments first, then SUPPLEMENTARY, SECONDARY, and finally SUPPLEMENTARY plus SECONDARY. Any remaining ties are reported in the same order as the input data.</p>
<p>When the <b>--template-coordinate</b> option is in use, the reads are sorted by:</p>

<dl> 
<dt>1.</dt> 
<dd>The earlier unclipped 5' coordinate of the template.  </dd> 
<dt>2.</dt> 
<dd>The higher unclipped 5' coordinate of the template.  </dd> 
<dt>3.</dt> 
<dd>The library (from the read group).  </dd> 
<dt>4.</dt> 
<dd>The molecular identifier (MI tag if present).  </dd> 
<dt>5.</dt> 
<dd>The read name.  </dd> 
<dt>6.</dt> 
<dd>If unpaired, or if R1 has the lower coordinates of the pair.</dd>
</dl>
<p>When none of the above options are in use, reads are sorted by reference (according to the order of the @SQ header records), then by position in the reference, and then by the REVERSE flag.</p>
<p><b>Note</b></p>

<p>Historically <b>samtools sort</b> also accepted a less flexible way of specifying the final and temporary output filenames:</p>
<dl> 
 
<dd>samtools sort [<b>-f</b>] [<b>-o</b>] <i>in.bam out.prefix</i></dd>
</dl>
<p>This has now been removed. The previous <i>out.prefix</i> argument (and <b>-f</b> option, if any) should be changed to an appropriate combination of <b>-T</b> <i>PREFIX</i> and <b>-o</b> <i>FILE</i>. The previous <b>-o</b> option should be removed, as output defaults to standard output.</p>
 <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute with numerous subsequent modifications.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-collate</i>(1), <i>samtools-merge</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
