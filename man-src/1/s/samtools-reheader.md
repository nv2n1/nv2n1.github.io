---
title: "samtools-reheader(1)"
name: "samtools-reheader"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-reheader/"
description: "samtools-reheader – replaces the header in the input file"
---

<p>samtools-reheader – replaces the header in the input file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools reheader [-iP] [-c CMD | in.header.sam] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Replace the header in <i>in.bam</i> with the header in <i>in.header.sam</i>. This command is much faster than replacing the header with a BAM→SAM→BAM conversion.</p>
<p>By default this command outputs the BAM or CRAM file to standard output (stdout), but for CRAM format files it has the option to perform an in-place edit, both reading and writing to the same file. No validity checking is performed on the header, nor that it is suitable to use with the sequence data itself.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-P, --no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>-i, --in-place</b></dt> 
<dd>Perform the header edit in-place, if possible. This only works on CRAM files and only if there is sufficient room to store the new header. The amount of space available will differ for each CRAM file.</dd> 
<dt><b>-c, --command </b><i>CMD</i></dt> 
<dd>Allow the header from <i>in.bam</i> to be processed by external <i>CMD</i> and read back the result. When used in this manner, the external header file <i>in.header.sam</i> has to be omitted. <p><i>CMD</i> must take the original header through stdin in SAM format and output the modified header to stdout. <i>CMD</i> is passed to the system's command shell. Care should be taken to ensure the command is quoted correctly to avoid unwanted shell expansions (for example of $ variables).</p> <p><i>CMD</i> must return an exit status of zero.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<ul> <li>Remove comment lines  <pre>samtools reheader -c 'grep -v ^@CO' in.bam
    </pre>  </li> <li>Add “Chr” prefix to chromosome names. Note extra backslashes before dollar signs to prevent unwanted shell variable expansion.  <pre>samtools reheader -c 'perl -pe &quot;s/^(@SQ.*)(\tSN:)(\d+|X|Y|MT)(\s|\$)/\$1Chr\$2\$3/&quot;' in.bam
    </pre>  </li> <li>Remove “Chr” prefix  <pre>samtools reheader -c 'perl -pe &quot;s/^(@SQ.*)(\tSN:)Chr/\$1\$2/&quot;' in.bam
    </pre>   </li>
</ul> <h2>AUTHOR</h2>
<p>Written by Heng Li with modifications by James Bonfield and Valeriu Ohan, all from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
