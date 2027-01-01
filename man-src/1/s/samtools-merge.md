---
title: "samtools-merge(1)"
name: "samtools-merge"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-merge/"
description: "samtools-merge – merges multiple sorted files into a single file"
---

<p>samtools-merge – merges multiple sorted files into a single file</p> <h2>SYNOPSIS</h2>
<p>samtools merge [options] -o out.bam [options] in1.bam ... inN.bam</p><p>samtools merge [options] out.bam in1.bam ... inN.bam</p><h2>DESCRIPTION</h2>
<p>Merge multiple sorted alignment files, producing a single sorted output file that contains all the input records and maintains the existing sort order.</p>
<p>The output file can be specified via <b>-o</b> as shown in the first synopsis. Otherwise the first non-option filename argument is taken to be <i>out.bam</i> rather than an input file, as in the second synopsis. There is no default; to write to standard output (or to a pipe), use either “<b>-o -</b>” or the equivalent using “<b>-</b>” as the first filename argument.</p>
<p>If <b>-h</b> is specified the @SQ headers of input files will be merged into the specified header, otherwise they will be merged into a composite header created from the input headers. If in the process of merging @SQ lines for coordinate sorted input files, a conflict arises as to the order (for example input1.bam has @SQ for a,b,c and input2.bam has b,a,c) then the resulting output file will need to be re-sorted back into coordinate order.</p>
<p>Unless the <b>-c</b> or <b>-p</b> flags are specified then when merging @RG and @PG records into the output header then any IDs found to be duplicates of existing IDs in the output header will have a suffix appended to them to differentiate them from similar header records from other files and the read records will be updated to reflect this.</p>
<p>The ordering of the records in the input files must match the usage of the <b>-n</b>, <b>-N</b>, <b>-t</b> and <b>--template-coordinate</b> command-line options. If they do not, the output order will be undefined. Note this also extends to disallowing mixing of &quot;queryname&quot; files with a combination of natural and lexicographical sort orders. See <b>sort</b> for information about record ordering.</p>
<p>Problems may arise when attempting to merge thousands of files together. The operating system may impose a limit on the maximum number of simultaneously open files. See <b>ulimit -n</b> for more information. Additionally many files being read from simultaneously may cause a certain amount of &quot;disk thrashing&quot;. To partially alleviate this the merge command will load 1MB of data at a time from each file, but this in turn adds to the overall merge program memory usage. Please take this into account when setting memory limits.</p>
<p>In extreme cases, it may be necessary to reduce the problem to fewer files by successively merging subsets before a second round of merging.</p>

<dl> 
<dt><b>-1</b></dt> 
<dd>Use Deflate compression level 1 to compress the output.</dd> 
<dt><b>-b</b><i> FILE</i></dt> 
<dd>List of input BAM files, one file per line.</dd> 
<dt><b>-f</b></dt> 
<dd>Force to overwrite the output file if present.</dd> 
<dt><b>-h</b><i> FILE</i></dt> 
<dd>Use the lines of <i>FILE</i> as `@' headers to be copied to <i>out.bam</i>, replacing any header lines that would otherwise be copied from <i>in1.bam</i>. (<i>FILE</i> is actually in SAM format, though any alignment records it may contain are ignored.)</dd> 
<dt><b>-n</b></dt> 
<dd>The input alignments are sorted by read names using an alpha-numeric ordering, rather than by chromosomal coordinates. The alpha-numeric or “natural” sort order detects runs of digits in the strings and sorts these numerically. Hence &quot;a7b&quot; appears before &quot;a12b&quot;. Note this is not suitable where hexadecimal values are in use.</dd> 
<dt><b>-N</b></dt> 
<dd>The input alignments are sorted by read names using a lexicographical ordering, rather than by chromosomal coordinates. Unlike <b>-n</b> no detection of numeric components is used, instead relying purely on the ASCII value of each character. Hence &quot;x12&quot; comes before &quot;x7&quot; as &quot;1&quot; is before &quot;7&quot; in ASCII. This is a more appropriate name sort order where all digits in names are already zero-padded and/or hexadecimal values are being used.</dd> 
<dt><b>-o</b><i> FILE</i></dt> 
<dd>Write merged output to <i>FILE</i>, specifying the filename via an option rather than as the first filename argument. When <b>-o</b> is used, all non-option filename arguments specify input files to be merged.</dd> 
<dt><b>-t TAG</b></dt> 
<dd>The input alignments have been sorted by the value of TAG, then by either position or name (if <b>-n</b> is given).</dd> 
<dt><b>--template-coordinate</b></dt> 
<dd>Input files are sorted by template-coordinate.</dd> 
<dt><b>-R</b><i> STR</i></dt> 
<dd>Merge files in the specified region indicated by <i>STR</i> [null]</dd> 
<dt><b>-r</b></dt> 
<dd>Attach an RG tag to each alignment. The tag value is inferred from file names.</dd> 
<dt><b>-u</b></dt> 
<dd>Uncompressed BAM output</dd> 
<dt><b>-c</b></dt> 
<dd>When several input files contain @RG headers with the same ID, emit only one of them (namely, the header line from the first file we find that ID in) to the merged output file. Combining these similar headers is usually the right thing to do when the files being merged originated from the same file. <p>Without <b>-c</b>, all @RG headers appear in the output file, with random suffixes added to their IDs where necessary to differentiate them.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Similarly, for each @PG ID in the set of files to merge, use the @PG line of the first file we find that ID in rather than adding a suffix to differentiate similar IDs.</dd> 
<dt><b>-X</b></dt> 
<dd>If this option is set, it will allows user to specify customized index file location(s) if the data folder does not contain any index file. See <b>EXAMPLES</b> section for sample of usage.</dd> 
<dt><b>-L</b><i> FILE</i></dt> 
<dd>BED file for specifying multiple regions on which the merge will be performed. This option extends the usage of <b>-R</b> option and cannot be used concurrently with it.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>o</dt> 
<dd>Attach the <b>RG</b> tag while merging sorted alignments:  <pre>printf '@RG\tID:ga\tSM:hs\tLB:ga\tPL:ILLUMINA\n@RG\tID:454\tSM:hs\tLB:454\tPL:LS454\n' &gt; rg.txt
samtools merge -rh rg.txt merged.bam ga.bam 454.bam
    </pre> <p>The value in a <b>RG</b> tag is determined by the file name the read is coming from. In this example, in the <i>merged.bam</i>, reads from <i>ga.bam</i> will be attached <i>RG:Z:ga</i>, while reads from <i>454.bam</i> will be attached <i>RG:Z:454</i>.</p>  </dd> 
<dt>o</dt> 
<dd>Include customized index file as a part of arguments:  <pre>samtools merge [options] -X &lt;out.bam&gt; &lt;/data_folder/in1.bam&gt; [&lt;/data_folder/in2.bam&gt; ... &lt;/data_folder/inN.bam&gt;] &lt;/index_folder/index1.bai&gt; [&lt;/index_folder/index2.bai&gt; ... &lt;/index_folder/indexN.bai&gt;]
    </pre>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-sort</i>(1), <i><a href="/docs/linux/man/5-sam/">sam</a></i>(5)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
