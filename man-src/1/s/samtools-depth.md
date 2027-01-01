---
title: "samtools-depth(1)"
name: "samtools-depth"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-depth/"
description: "samtools-depth – computes the read depth at each position or region"
---

<p>samtools-depth – computes the read depth at each position or region</p> <h2>SYNOPSIS</h2>
<pre><code>samtools depth [options] [in1.sam|in1.bam|in1.cram [in2.sam|in2.bam|in2.cram] [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Computes the depth at each position or region.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Output all positions (including those with zero depth)</dd> 
<dt><b>-a -a, -aa</b></dt> 
<dd>Output absolutely all positions, including unused reference sequences. Note that when used in conjunction with a BED file the -a option may sometimes operate as if -aa was specified if the reference sequence has coverage outside of the region specified in the BED file.</dd> 
<dt><b>-b </b><i>FILE</i></dt> 
<dd>Compute depth at list of positions or regions in specified BED <i>FILE.</i> []</dd> 
<dt><b>-f </b><i>FILE</i></dt> 
<dd>Use the BAM files specified in the <i>FILE</i> (a file of filenames, one file per line) []</dd> 
<dt><b>-H</b></dt> 
<dd>Write a comment line showing column names at the beginning of the output. The names are CHROM, POS, and then the input file name for each depth column. If one of the inputs came from stdin, the name “-” will be used for the corresponding column.</dd> 
<dt><b>-l </b><i>INT</i></dt> 
<dd>Ignore reads shorter than <i>INT</i>. This is the number of bases in the sequence, minus any soft clips.</dd> 
<dt><b>-m, -d </b><i>INT</i></dt> 
<dd>(Deprecated since 1.13) This option previously limited the depth to a maximum value. It is still accepted as an option, but ignored. <p>Note for single files, the behaviour of old <b>samtools depth -J -q0 -d</b> <i>INT FILE</i> is identical to <b>samtools mpileup -A -Q0 -x -d</b> <i>INT FILE</i> <b>| cut -f 1,2,4</b></p> </dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Write output to <i>FILE</i>. Using “-” for <i>FILE</i> will send the output to stdout (also the default if this option is not used).</dd> 
<dt><b>-q, --min-BQ </b><i>INT</i></dt> 
<dd>Only count reads with base quality greater than or equal to <i>INT</i></dd> 
<dt><b>-Q, --min-MQ </b><i>INT</i></dt> 
<dd>Only count reads with mapping quality greater than or equal to <i>INT</i></dd> 
<dt><b>-r </b><i>CHR</i><b>:</b><i>FROM</i><b>-</b><i>TO</i></dt> 
<dd>Only report depth in specified region.</dd> 
<dt><b>-X</b></dt> 
<dd>If this option is set, it will allow the user to specify customized index file location(s) if the data folder does not contain any index file. Example usage: samtools depth [options] -X /data_folder/in1.bam [/data_folder/in2.bam [...]] /index_folder/index1.bai [/index_folder/index2.bai [...]]</dd> 
<dt><b>-g </b><i>FLAGS</i></dt> 
<dd>By default, reads that have any of the flags UNMAP, SECONDARY, QCFAIL, or DUP set are skipped. To include these reads back in the analysis, use this option together with the desired flag or flag combination. <i>FLAGS</i> can be specified in hex by beginning with `0x' (i.e. /^0x[0-9A-F]+/), in octal by beginning with `0' (i.e. /^0[0-7]+/), as a decimal number not beginning with '0' or as a comma-separated list of flag names. [0] <p>For a list of flag names see <i>samtools-flags</i>(1).</p> </dd> 
<dt><b>-G </b><i>FLAGS</i><b>, --excl-flags </b><i>FLAGS</i></dt> 
<dd>Discard reads that have any of the flags specified by <i>FLAGS</i> set. FLAGS are specified as for the <b>-g</b> option. [UNMAP,SECONDARY,QCFAIL,DUP]</dd> 
<dt><b>--incl-flags </b><i>FLAGS</i></dt> 
<dd>Only include reads with at least one bit set in <i>FLAGS</i> present in the FLAG field. FLAGS are specified as for the <b>-g</b> option. [0]</dd> 
<dt><b>--require-flags </b><i>FLAGS</i></dt> 
<dd>Only include reads with all bits set in <i>FLAGS</i> present in the FLAG field. FLAGS are specified as for the <b>-g</b> option. [0]</dd> 
<dt><b>-J</b></dt> 
<dd>Include reads with deletions in depth computation.</dd> 
<dt><b>-s</b></dt> 
<dd>For the overlapping section of a read pair, count only the bases of the first read. Note this algorithm changed in 1.13 so the results may differ slightly to older releases.  </dd>
</dl> <h2>CAVEATS</h2>
<p>It may appear that &quot;samtools depth&quot; is simply &quot;samtools mpileup&quot; with some of the columns removed, and indeed earlier versions of this command were just this. However both then and now there are subtle differences in parameters which make the two not entirely comparable. Differences, other than the obvious speed benefits, include:</p>

<dl> 
<dt>o</dt> 
<dd>Deletions (CIGAR element &quot;D&quot;) are ignored by default in &quot;depth&quot;. These may be counted by adding the <b>-J</b> option. &quot;Mpileup&quot; always counts the deleted bases, and has no option to toggle this.  </dd> 
<dt>o</dt> 
<dd>Beware there are idiosyncrasies in option naming. Specifically <b>-q</b> and <b>-Q</b> options have their meanings swapped between &quot;depth&quot; and &quot;mpileup&quot;.  </dd> 
<dt>o</dt> 
<dd>The removal of overlapping sequences (option <b>-s</b>) is on by default in &quot;mpileup&quot; and off by default in &quot;depth&quot;. Additionally the overlap removal algorithm differs, giving subtle changes when Ns are present in the sequence. Also any paired read is considered for overlap removal by &quot;depth&quot;, rather than only those with the properly-paired flag set (&quot;mpileup&quot;). See above for a more detailed description.  </dd> 
<dt>o</dt> 
<dd>The default minimum quality value is 0 for &quot;depth&quot; and 13 for &quot;mpileup&quot;.  </dd> 
<dt>o</dt> 
<dd>Specifying multiple BAMs will produce one depth column per file with &quot;depth&quot;, but these are merged in &quot;mpileup&quot;.  </dd> 
<dt>o</dt> 
<dd>&quot;Depth&quot; doesn't have a maximum depth limit, while &quot;mpileup&quot; defaults to a maximum of 8000.  </dd> 
<dt>o</dt> 
<dd>If a reference is specified to &quot;mpileup&quot; the BAQ algorithm will be used to adjust quality values, although it can be disabled. &quot;Depth&quot; never uses BAQ. <br/></dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li and James Bonfield from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-mpileup</i>(1), <i>samtools-coverage</i>(1), <i>samtools-sort</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
