---
title: "samtools-coverage(1)"
name: "samtools-coverage"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-coverage/"
description: "samtools-coverage – produces a histogram or table of coverage per chromosome"
---

<p>samtools-coverage – produces a histogram or table of coverage per chromosome</p> <h2>SYNOPSIS</h2>
<pre><code>samtools coverage [options] [in1.sam|in1.bam|in1.cram [in2.sam|in2.bam|in2.cram] [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Computes the coverage at each position or region and draws an ASCII-art histogram or tabulated text.</p>
<p>Coverage is defined as the percentage of positions within each bin with at least one base aligned against it.</p>
<p>The tabulated form uses the following headings.</p>

<table> <tr> <td><b>rname</b></td> <td>Reference name / chromosome</td> </tr> <tr> <td><b>startpos</b></td> <td>Start position</td> </tr> <tr> <td><b>endpos</b></td> <td>End position (or sequence length)</td> </tr> <tr> <td><b>numreads</b></td> <td>Number reads aligned to the region (after filtering)</td> </tr> <tr> <td><b>covbases</b></td> <td>Number of covered bases with depth &gt;= 1</td> </tr> <tr> <td><b>coverage</b></td> <td>Percentage of covered bases [0..100]</td> </tr> <tr> <td><b>meandepth</b></td> <td>Mean depth of coverage</td> </tr> <tr> <td><b>meanbaseq</b></td> <td>Mean baseQ in covered region</td> </tr> <tr> <td><b>meanmapq</b></td> <td>Mean mapQ of selected reads</td> </tr>
</table>
 <h2>OPTIONS</h2>
<p>Input options:</p>

<dl> 
<dt><b>-b, --bam-list</b><i> FILE</i></dt> 
<dd>List of input BAM files, one file per line [null]</dd> 
<dt><b>-l, --min-read-len</b><i> INT</i></dt> 
<dd>Ignore reads shorter than <i>INT</i> base pairs [0]</dd> 
<dt><b>-q, --min-MQ</b><i> INT</i></dt> 
<dd>Minimum mapping quality for an alignment to be used [0]</dd> 
<dt><b>-Q, --min-BQ</b><i> INT</i></dt> 
<dd>Minimum base quality for a base to be considered [0]</dd> 
<dt><b>--rf, --incl-flags</b><i> STR|INT</i></dt> 
<dd>Required flags: skip reads with mask bits unset [null]</dd> 
<dt><b>--ff, --excl-flags</b><i> STR|INT</i></dt> 
<dd>Filter flags: skip reads with mask bits set [UNMAP,SECONDARY,QCFAIL,DUP]</dd> 
<dt><b>-d, --depth</b><i> INT</i></dt> 
<dd>Maximum allowed coverage depth [1000000]. If 0, depth is set to the maximum integer value effectively removing any depth limit.  </dd>
</dl>
<p>Output options:</p>

<dl> 
<dt><b>-m, --histogram</b></dt> 
<dd>Show histogram instead of tabular output.</dd> 
<dt><b>-D, --plot-depth</b></dt> 
<dd>As above but displays the depth of coverage instead of the percent of coverage. This option can be used to visualize copy number variations in the terminal.</dd> 
<dt><b>-A, --ascii</b></dt> 
<dd>Show only ASCII characters in histogram using colon and fullstop for full and half height characters.</dd> 
<dt><b>-o, --output</b><i> FILE</i></dt> 
<dd>Write output to FILE [stdout].</dd> 
<dt><b>-H, --no-header</b></dt> 
<dd>Don't print a header in tabular mode.</dd> 
<dt><b>-w, --n-bins</b><i> INT</i></dt> 
<dd>Number of bins in histogram. [terminal width - 40]</dd> 
<dt><b>-r, --region</b><i> REG</i></dt> 
<dd>Show specified region. Format: chr:start-end.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Shows command help.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Running coverage in tabular mode, on a specific region, with tabs shown as spaces for clarity in this man page.</p>

<pre>samtools coverage -r chr1:1M-12M input.bam
#rname  startpos  endpos    numreads  covbases  coverage  meandepth  meanbaseq  meanmapq
chr1    1000000   12000000  528695    1069995   9.72723   3.50281    34.4       55.8
</pre>
<p>An example of the histogram output is below, with ASCII block characters replaced by &quot;#&quot; for rendering in this man page.</p>

<pre>samtools coverage -A -w 32 -r chr1:1M-12M input.bam
chr1 (249.25Mbp)
&gt;  24.19% | .                              | Number of reads: 528695
&gt;  21.50% |::                              |     (132000 filtered)
&gt;  18.81% |::                              | Covered bases:   1.07Mbp
&gt;  16.12% |::                           :  | Percent covered: 9.727%
&gt;  13.44% |::  :  .       ::            : :| Mean coverage:   3.5x
&gt;  10.75% |:: ::  :       ::          : : :| Mean baseQ:      34.4
&gt;   8.06% |:::::  :       ::        : : : :| Mean mapQ:       55.8
&gt;   5.37% |::::: ::      :::      : ::::: :| 
&gt;   2.69% |::::: :::     :::  ::: :::::::::| Histo bin width: 343.8Kbp
&gt;   0.00% |:::::::::::. :::::::::::::::::::| Histo max bin:   26.873%
        1.00M     4.44M     7.87M       12.00M 
</pre>

<pre>samtools coverage  -m -r 'chr1:24500000-25600000' --plot-depth -w 32 -A input.bam
chr1 (249.25Mbp)
&gt;    38.8 |            .:::::::            | Number of reads: 283218
&gt;    34.5 |            ::::::::            |     (3327 filtered)
&gt;    30.2 |           :::::::::.           | Covered bases:   1.10Mbp
&gt;    25.9 |.:::::.:.::::::::::::::::::::::.| Percent covered: 99.83%
&gt;    21.6 |::::::::::::::::::::::::::::::::| Mean coverage:   33.2x
&gt;    17.2 |::::::::::::::::::::::::::::::::| Mean baseQ:      37.2
&gt;    12.9 |::::::::::::::::::::::::::::::::| Mean mapQ:       59.3
&gt;     8.6 |::::::::::::::::::::::::::::::::|
&gt;     4.3 |::::::::::::::::::::::::::::::::| Histo bin width: 34.5Kbp
&gt;     0.0 |::::::::::::::::::::::::::::::::| Histo max cov:   43.117
        24.50M    24.84M    25.19M      25.60M
</pre>

 <h2>AUTHOR</h2>
<p>Written by Florian P Breitwieser.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-depth</i>(1),</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
