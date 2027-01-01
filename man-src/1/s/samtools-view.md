---
title: "samtools-view(1)"
name: "samtools-view"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-view/"
description: "samtools-view – views and converts SAM/BAM/CRAM files"
---

<p>samtools-view – views and converts SAM/BAM/CRAM files</p> <h2>SYNOPSIS</h2>
<pre><code>samtools view [options] in.sam|in.bam|in.cram [region...]</code></pre><h2>DESCRIPTION</h2>
<p>With no options or regions specified, prints all alignments in the specified input alignment file (in SAM, BAM, or CRAM format) to standard output in SAM format (with no header).</p>
<p>You may specify one or more space-separated region specifications after the input filename to restrict output to only those alignments which overlap the specified region(s). Use of region specifications requires a coordinate-sorted and indexed input file (in BAM or CRAM format).</p>
<p>The <b>-b</b>, <b>-C</b>, <b>-1</b>, <b>-u</b>, <b>-h</b>, <b>-H</b>, and <b>-c</b> options change the output format from the default of headerless SAM, and the <b>-o</b> and <b>-U</b> options set the output file name(s).</p>
<p>The <b>-t</b> and <b>-T</b> options provide additional reference data. One of these two options is required when SAM input does not contain @SQ headers, and the <b>-T</b> option is required whenever writing CRAM output.</p>
<p>The <b>-L</b>, <b>-M</b>, <b>-N</b>, <b>-r</b>, <b>-R</b>, <b>-d</b>, <b>-D</b>, <b>-s</b>, <b>-q</b>, <b>-l</b>, <b>-m</b>, <b>-f</b>, <b>-F</b>, <b>-G</b>, and <b>--rf</b> options filter the alignments that will be included in the output to only those alignments that match certain criteria.</p>
<p>The <b>-p</b>, option sets the UNMAP flag on filtered alignments then writes them to the output file.</p>
<p>The <b>-x</b>, <b>-B</b>, <b>--add-flags</b>, and <b>--remove-flags</b> options modify the data which is contained in each alignment.</p>
<p>The <b>-X</b> option can be used to allow user to specify customized index file location(s) if the data folder does not contain any index file. See <b>EXAMPLES</b> section for sample of usage.</p>
<p>Finally, the <b>-@</b> option can be used to allocate additional threads to be used for compression, and the <b>-?</b> option requests a long help message.</p>

<dl> 
<dt><b>REGIONS:</b></dt> 

</dl>
<p>Regions can be specified as: RNAME[:STARTPOS[-ENDPOS]] and all position coordinates are 1-based.</p><p>Important note: when multiple regions are given, some alignments may be output multiple times if they overlap more than one of the specified regions.</p>
<p>Examples of region specifications:</p>
<dl> 
<dt><b>chr1</b></dt> 
<dd>Output all alignments mapped to the reference sequence named `chr1' (i.e. @SQ SN:chr1).</dd> 
<dt><b>chr2:1000000</b></dt> 
<dd>The region on chr2 beginning at base position 1,000,000 and ending at the end of the chromosome.</dd> 
<dt><b>chr3:1000-2000</b></dt> 
<dd>The 1001bp region on chr3 beginning at base position 1,000 and ending at base position 2,000 (including both end positions).</dd> 
<dt><b>'*'</b></dt> 
<dd>Output the unmapped reads at the end of the file. (This does not include any unmapped reads placed on a reference sequence alongside their mapped mates.)</dd> 
<dt><b>.</b></dt> 
<dd>Output all alignments. (Mostly unnecessary as not specifying a region at all has the same effect.)</dd>
</dl> 
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--bam</b></dt> 
<dd>Output in the BAM format.</dd> 
<dt><b>-C</b>, <b>--cram</b></dt> 
<dd>Output in the CRAM format (requires -T).</dd> 
<dt><b>-1</b>, <b>--fast</b></dt> 
<dd>Enable fast compression. This also changes the default output format to BAM, but this can be overridden by the explicit format options or using a filename with a known suffix.</dd> 
<dt><b>-u</b>, <b>--uncompressed</b></dt> 
<dd>Output uncompressed data. This also changes the default output format to BAM, but this can be overridden by the explicit format options or using a filename with a known suffix. <p>This option saves time spent on compression/decompression and is thus preferred when the output is piped to another samtools command.</p> </dd> 
<dt><b>-h</b>, <b>--with-header</b></dt> 
<dd>Include the header in the output.</dd> 
<dt><b>-H</b>, <b>--header-only</b></dt> 
<dd>Output the header only.</dd> 
<dt><b>--no-header</b></dt> 
<dd>When producing SAM format, output alignment records but not headers. This is the default; the option can be used to reset the effect of <b>-h</b>/<b>-H</b>.</dd> 
<dt><b>-c</b>, <b>--count</b></dt> 
<dd>Instead of printing the alignments, only count them and print the total number. All filter options, such as <b>-f</b>, <b>-F</b>, and <b>-q</b>, are taken into account. The <b>-p</b> option is ignored in this mode.</dd> 
<dt><b>--save-counts </b><i>FILE</i></dt> 
<dd>Save data on the number of records processed, accepted and rejected by any filter options to <i>FILE</i>. The data is stored in JSON format. The counts only include records that are processed through the filtering options. Any records skipped while iterating over regions will not be included, so the number processed may be less than the total number of records in the file. If used with the <b>--fetch-pairs</b> option, counts will be given for records processed during the second pass over the data.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Output long help and exit immediately.</dd> 
<dt><b>-o </b><i>FILE</i><b>, --output </b><i>FILE</i></dt> 
<dd>Output to <i>FILE [stdout].</i></dd> 
<dt><b>-U </b><i>FILE</i><b>, --unoutput </b><i>FILE</i><b>, --output-unselected </b><i>FILE</i></dt> 
<dd>Write alignments that are <i>not</i> selected by the various filter options to <i>FILE</i>. When this option is used, all alignments (or all alignments intersecting the <i>regions</i> specified) are written to either the output file or this file, but never both.</dd> 
<dt><b>-p</b>, <b>--unmap</b></dt> 
<dd>Set the UNMAP flag on alignments that are not selected by the filter options. These alignments are then written to the normal output. This is not compatible with <b>-U</b>.</dd> 
<dt><b>-t </b><i>FILE</i><b>, --fai-reference </b><i>FILE</i></dt> 
<dd>A tab-delimited <i>FILE</i>. Each line must contain the reference name in the first column and the length of the reference in the second column, with one line for each distinct reference. Any additional fields beyond the second column are ignored. This file also defines the order of the reference sequences in sorting. If you run: `samtools faidx &lt;ref.fa&gt;', the resulting index file <i>&lt;ref.fa&gt;.fai</i> can be used as this <i>FILE</i>.</dd> 
<dt><b>-T </b><i>FILE</i><b>, --reference </b><i>FILE</i></dt> 
<dd>A FASTA format reference <i>FILE</i>, optionally compressed by <b>bgzip</b> and ideally indexed by <b>samtools</b> <b>faidx</b>. If an index is not present one will be generated for you, if the reference file is local. <p>If the reference file is not local, but is accessed instead via an https://, s3:// or other URL, the index file will need to be supplied by the server alongside the reference. It is possible to have the reference and index files in different locations by supplying both to this option separated by the string &quot;##idx##&quot;, for example:</p> <p><b>-T ftp://x.com/ref.fa##idx##ftp://y.com/index.fa.fai</b></p> <p>However, note that only the location of the reference will be stored in the output file header. If this method is used to make CRAM files, the cram reader may not be able to find the index, and may not be able to decode the file unless it can get the references it needs using a different method.</p> </dd> 
<dt><b>-L </b><i>FILE</i><b>, --target-file </b><i>FILE</i><b>, --targets-file </b><i>FILE</i></dt> 
<dd>Only output alignments overlapping the input BED <i>FILE</i> [null].</dd> 
<dt><b>-M</b>, <b>--use-index</b></dt> 
<dd>Use the multi-region iterator on the union of a BED file and command-line region arguments. This avoids re-reading the same regions of files so can sometimes be much faster. Note this also removes duplicate sequences. Without this a sequence that overlaps multiple regions specified on the command line will be reported multiple times. The usage of a BED file is optional and its path has to be preceded by <b>-L</b> option.</dd> 
<dt><b>--region-file </b><i>FILE</i><b>, --regions-file </b><i>FILE</i></dt> 
<dd>Use an index and multi-region iterator to only output alignments overlapping the input BED <i>FILE</i>. Equivalent to <b>-M -L </b><i>FILE</i> or <b>--use-index --target-file</b> <i>FILE</i>.</dd> 
<dt><b>-N </b><i>FILE</i><b>, --qname-file </b><i>FILE</i></dt> 
<dd>Output only alignments with read names listed in <i>FILE</i>. If <i>FILE</i> starts with <b>^</b> then the operation is negated and only outputs alignment with read groups not listed in <i>FILE</i>. It is not permissible to mix both the filter-in and filter-out style syntax in the same command.</dd> 
<dt><b>-r </b><i>STR</i><b>, --read-group </b><i>STR</i></dt> 
<dd>Output alignments in read group <i>STR</i> [null]. Note that records with no <b>RG</b> tag will also be output when using this option. This behaviour may change in a future release.</dd> 
<dt><b>-R </b><i>FILE</i><b>, --read-group-file </b><i>FILE</i></dt> 
<dd>Output alignments in read groups listed in <i>FILE</i> [null]. If <i>FILE</i> starts with <b>^</b> then the operation is negated and only outputs alignment with read names not listed in <i>FILE</i>. It is not permissible to mix both the filter-in and filter-out style syntax in the same command. Note that records with no <b>RG</b> tag will also be output when using this option. This behaviour may change in a future release.</dd> 
<dt><b>-d </b><i>STR1[:STR2]</i><b>, --tag </b><i>STR1[:STR2]</i></dt> 
<dd>Only output alignments with tag <i>STR1</i> and associated value <i>STR2</i>, which can be a string or an integer [null]. The value can be omitted, in which case only the tag is considered. <p>Note that this option does not specify a tag type. For example, use <b>-d XX:42</b> to select alignments with an <b>XX:i:42</b> field, not <b>-d XX:i:42</b>.</p> </dd> 
<dt><b>-D </b><i>STR:FILE</i><b>, --tag-file </b><i>STR:FILE</i></dt> 
<dd>Only output alignments with tag <i>STR</i> and associated values listed in <i>FILE</i> [null].</dd> 
<dt><b>-q </b><i>INT</i><b>, --min-MQ </b><i>INT</i></dt> 
<dd>Skip alignments with MAPQ smaller than <i>INT</i> [0].</dd> 
<dt><b>-l </b><i>STR</i><b>, --library </b><i>STR</i></dt> 
<dd>Only output alignments in library <i>STR</i> [null].</dd> 
<dt><b>-m </b><i>INT</i><b>, --min-qlen </b><i>INT</i></dt> 
<dd>Only output alignments with number of CIGAR bases consuming query sequence ≥ <i>INT</i> [0]</dd> 
<dt><b>-e </b><i>STR</i><b>, --expr </b><i>STR</i></dt> 
<dd>Only include alignments that match the filter expression <i>STR</i>. The syntax for these expressions is described in the main <a href="/docs/linux/man/1-samtools/">samtools</a>(1) man page under the FILTER EXPRESSIONS heading.</dd> 
<dt><b>-f </b><i>FLAG</i><b>, --require-flags </b><i>FLAG</i></dt> 
<dd>Only output alignments with all bits set in <i>FLAG</i> present in the FLAG field. <i>FLAG</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names.  <p>For a list of flag names see <i>samtools-flags</i>(1).</p> </dd> 
<dt><b>-F </b><i>FLAG</i><b>, --excl-flags </b><i>FLAG</i><b>, --exclude-flags </b><i>FLAG</i></dt> 
<dd>Do not output alignments with any bits set in <i>FLAG</i> present in the FLAG field. <i>FLAG</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names.</dd> 
<dt><b>--rf </b><i>FLAG</i><b> , --incl-flags </b><i>FLAG</i><b>, --include-flags </b><i>FLAG</i></dt> 
<dd>Only output alignments with any bit set in <i>FLAG</i> present in the FLAG field. <i>FLAG</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names.</dd> 
<dt><b>-G </b><i>FLAG</i></dt> 
<dd>Do not output alignments with all bits set in <i>INT</i> present in the FLAG field. This is the opposite of <i>-f</i> such that <i>-f12 -G12</i> is the same as no filtering at all. <i>FLAG</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names.</dd> 
<dt><b>-x </b><i>STR</i><b>, --remove-tag </b><i>STR</i></dt> 
<dd>Read tag(s) to exclude from output (repeatable) [null]. This can be a single tag or a comma separated list. Alternatively the option itself can be repeated multiple times. <p>If the list starts with a `^' then it is negated and treated as a request to remove all tags except those in <i>STR</i>. The list may be empty, so <b>-x ^</b> will remove all tags.</p> <p>Note that tags will only be removed from reads that pass filtering.</p> </dd> 
<dt><b>--keep-tag </b><i>STR</i></dt> 
<dd>This keeps <i>only</i> tags listed in <i>STR</i> and is directly equivalent to <b>--remove-tag ^</b><i>STR</i>. Specifying an empty list will remove all tags. If both <b>--keep-tag</b> and <b>--remove-tag</b> are specified then <b>--keep-tag</b> has precedence. <p>Note that tags will only be removed from reads that pass filtering.</p> </dd> 
<dt><b>-B</b>, <b>--remove-B</b></dt> 
<dd>Collapse the backward CIGAR operation.</dd> 
<dt><b>--add-flags </b><i>FLAG</i></dt> 
<dd>Adds flag(s) to read. <i>FLAG</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names.</dd> 
<dt><b>--remove-flags </b><i>FLAG</i></dt> 
<dd>Remove flag(s) from read. <i>FLAG</i> is specified in the same way as with the <b>--add-flags</b> option.</dd> 
<dt><b>--subsample </b><i>FLOAT</i></dt> 
<dd>Output only a proportion of the input alignments, as specified by 0.0 ≤ <i>FLOAT</i> ≤ 1.0, which gives the fraction of templates/pairs to be kept. This subsampling acts in the same way on all of the alignment records in the same template or read pair, so it never keeps a read but not its mate.</dd> 
<dt><b>--subsample-seed </b><i>INT</i></dt> 
<dd>Subsampling seed used to influence <i>which</i> subset of reads is kept. When subsampling data that has previously been subsampled, be sure to use a different seed value from those used previously; otherwise more reads will be retained than expected. [0]</dd> 
<dt><b>-s </b><i>FLOAT</i></dt> 
<dd>Subsampling shorthand option: <b>-s </b><i>INT</i><b>.</b><i>FRAC</i> is equivalent to <b>--subsample-seed </b><i>INT</i><b> --subsample</b> 0.<i>FRAC</i>.</dd> 
<dt><b>-@ </b><i>INT</i><b>, --threads </b><i>INT</i></dt> 
<dd>Number of BAM compression threads to use in addition to main thread [0].</dd> 
<dt><b>-P</b>, <b>--fetch-pairs</b></dt> 
<dd>Retrieve pairs even when the mate is outside of the requested region. Enabling this option also turns on the multi-region iterator (<b>-M</b>). A region to search must be specified, either on the command-line, or using the <b>-L</b> option. The input file must be an indexed regular file. <p>This option first scans the requested region, using the <b>RNEXT</b> and <b>PNEXT</b> fields of the records that have the PAIRED flag set and pass other filtering options to find where paired reads are located. These locations are used to build an expanded region list, and a set of <b>QNAME</b>s to allow from the new regions. It will then make a second pass, collecting all reads from the originally-specified region list together with reads from additional locations that match the allowed set of <b>QNAME</b>s. Any other filtering options used will be applied to all reads found during this second pass.</p> <p>As this option links reads using <b>RNEXT</b> and <b>PNEXT</b>, it is important that these fields are set accurately. Use 'samtools fixmate' to correct them if necessary.</p> <p>Note that this option does not work with the <b>-c, --count</b>; <b>-U, --output-unselected</b>; or <b>-p, --unmap</b> options.</p> </dd> 
<dt><b>-S</b></dt> 
<dd>Ignored for compatibility with previous samtools versions. Previously this option was required if input was in SAM format, but now the correct format is automatically detected by examining the first few characters of input.</dd> 
<dt><b>-X</b>, <b>--customized-index</b></dt> 
<dd>Include customized index file as a part of arguments. See <b>EXAMPLES</b> section for sample of usage.</dd> 
<dt><b>-z </b><i>FLAGs</i><b>, --sanitize </b><i>FLAGs</i></dt> 
<dd>Perform some sanity checks on the state of SAM record fields, fixing up common mistakes made by aligners. These include soft-clipping alignments when they extend beyond the end of the reference, marking records as unmapped when they have reference * or position 0, and ensuring unmapped alignments have no CIGAR or mapping quality for unmapped alignments and no MD, NM, CG or SM tags. <p><i>FLAGs</i> is a comma-separated list of keywords chosen from the following list.</p>  </dd>
</dl> <dl> 
<dt>unmap</dt> 
<dd>The UNMAPPED BAM flag. This is set for reads with position &lt;= 0, reference name &quot;*&quot; or reads starting beyond the end of the reference. Note CIGAR &quot;*&quot; is permitted for mapped data so does not trigger this.</dd> 
<dt>pos</dt> 
<dd>Position and reference name fields. These may be cleared when a sequence is unmapped due to the coordinates being beyond the end of the reference. Selecting this may change the sort order of the file, so it is not a part of the <b>on</b> compound argument.</dd> 
<dt>mqual</dt> 
<dd>Mapping quality. This is set to zero for unmapped reads.</dd> 
<dt>cigar</dt> 
<dd>Modifies CIGAR fields, either by adding soft-clips for reads that overlap the end of the reference or by clearing it for unmapped reads.</dd> 
<dt>cigdup</dt> 
<dd>Canonicalises CIGAR by collapsing neighbouring elements with identical opcodes (provided the length field does not extend beyond 28-bits which is problematic for BAM). So for example 2M 3M becomes 5M, with spaces added for clarity only.</dd> 
<dt>cigarx</dt> 
<dd>Replaces CIGAR &quot;=&quot; and &quot;X&quot; codes with &quot;M&quot;. While &quot;=&quot; and &quot;X&quot; are valid codes, they are not supported by CRAM so this can aid validation and also improve support by some third party tools that do not cope with &quot;=&quot; and &quot;X&quot;. Note this implicitly also enables <b>cigdup</b> so 10=1X9= becomes 10M1M9M which then becomes 20M.</dd> 
<dt>aux</dt> 
<dd>For unmapped data, some auxiliary fields are meaningless and will be removed. These include NM, MD, CG and SM.</dd> 
<dt>off</dt> 
<dd>Perform no sanity fixing. This is the default</dd> 
<dt>on</dt> 
<dd>Sanitize data in a way that guarantees the same sort order. This is everything except for <b>pos</b> as it cannot be checked and <b>cigarx</b> as it is not erroneous data.</dd> 
<dt>all</dt> 
<dd>All sanitizing options except <b>cigarx</b>, including <b>pos</b>. Combine with <b>all,cigarx</b> to perform the &quot;=&quot; and &quot;X&quot; replacement too.</dd>
</dl> 
<dl> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>o</dt> 
<dd>Import SAM to BAM when <b>@SQ</b> lines are present in the header:  <pre>samtools view -bo aln.bam aln.sam
    </pre> <p>If <b>@SQ</b> lines are absent:</p>  <pre>samtools faidx ref.fa
samtools view -bt ref.fa.fai -o aln.bam aln.sam
    </pre> <p>where <i>ref.fa.fai</i> is generated automatically by the <b>faidx</b> command.</p>  </dd> 
<dt>o</dt> 
<dd>Convert a BAM file to a CRAM file using a local reference sequence.  <pre>samtools view -C -T ref.fa -o aln.cram aln.bam
    </pre>   </dd> 
<dt>o</dt> 
<dd>Convert a BAM file to a CRAM with NM and MD tags stored verbatim rather than calculating on the fly during CRAM decode, so that mixed data sets with MD/NM only on some records, or NM calculated using different definitions of mismatch, can be decoded without change. The second command demonstrates how to decode such a file. The request to not decode MD here is turning off auto-generation of both MD and NM; it will still emit the MD/NM tags on records that had these stored verbatim.  <pre>samtools view -C --output-fmt-option store_md=1 --output-fmt-option store_nm=1 -o aln.cram aln.bam
samtools view --input-fmt-option decode_md=0 -o aln.new.bam aln.cram
    </pre>  </dd> 
<dt>o</dt> 
<dd>An alternative way of achieving the above is listing multiple options after the <b>--output-fmt</b> or <b>-O</b> option. The commands below are equivalent to the two above.  <pre>samtools view -O cram,store_md=1,store_nm=1 -o aln.cram aln.bam
samtools view --input-fmt cram,decode_md=0 -o aln.new.bam aln.cram
    </pre>   </dd> 
<dt>o</dt> 
<dd>Include customized index file as a part of arguments.  <pre>samtools view [options] -X /data_folder/data.bam /index_folder/data.bai chrM:1-10
    </pre>   </dd> 
<dt>o</dt> 
<dd>Output alignments in read group <b>grp2</b> (records with no <b>RG</b> tag will also be in the output).  <pre>samtools view -r grp2 -o /data_folder/data.rg2.bam /data_folder/data.bam
    </pre>   </dd> 
<dt>o</dt> 
<dd>Only keep reads with tag <b>BC</b> and were the barcode matches the barcodes listed in the barcode file.  <pre>samtools view -D BC:barcodes.txt -o /data_folder/data.barcodes.bam /data_folder/data.bam
    </pre>   </dd> 
<dt>o</dt> 
<dd>Only keep reads with tag <b>RG</b> and read group <b>grp2</b>. This does almost the same than <b>-r grp2</b> but will not keep records without the <b>RG</b> tag.  <pre>samtools view -d RG:grp2 -o /data_folder/data.rg2_only.bam /data_folder/data.bam
    </pre>   </dd> 
<dt>o</dt> 
<dd>Remove the actions of samtools markdup. Clear the duplicate flag and remove the <b>dt</b> tag, keep the header.  <pre>samtools view -h --remove-flags DUP -x dt -o /data_folder/dat.no_dup_markings.bam /data_folder/data.bam
    </pre>   </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-tview</i>(1), <i><a href="/docs/linux/man/5-sam/">sam</a></i>(5)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
