---
title: "samtools-cat(1)"
name: "samtools-cat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-cat/"
description: "samtools-cat – concatenate files together"
---

<p>samtools-cat – concatenate files together</p> <h2>SYNOPSIS</h2>
<pre><code>samtools cat [-b list] [-h header.sam] [-o out.bam] in1.bam in2.bam [ ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Concatenate BAMs or CRAMs. Although this works on either BAM or CRAM, all input files must be the same format as each other. The sequence dictionary of each input file must be identical, although this command does not check this. This command uses a similar trick to <b>reheader</b> which enables fast BAM concatenation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b </b><i>FOFN</i></dt> 
<dd>Read the list of input BAM or CRAM files from <i>FOFN</i>. These are concatenated prior to any files specified on the command line. Multiple <b>-b</b> <i>FOFN</i> options may be specified to concatenate multiple lists of BAM/CRAM files.</dd> 
<dt><b>-h </b><i>FILE</i></dt> 
<dd>Uses the SAM header from <i>FILE</i>. By default the header is taken from the first file to be concatenated.</dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Write the concatenated output to <i>FILE</i>. By default this is sent to stdout.</dd> 
<dt><b>-q</b></dt> 
<dd>[CRAM only] Query the number of containers in the CRAM file. The output is the filename, the number of containers, and the first and last container number as an inclusive range, with one file per line. <p>Note this works in conjunction with the <b>-r </b><i>RANGE</i> option, in which case the 3rd and 4th columns become useful for identifying which containers span the requested range.</p> </dd> 
<dt><b>-r </b><i>RANGE</i></dt> 
<dd>[CRAM only] Filter the CRAM file to a specific <i>RANGE</i>. This can be the usual chromosome:start-end syntax, or &quot;*&quot; for unmapped records at the end of alignments. <p>If the range is of the form &quot;#:start-end&quot; then the start and end coordinates are interpreted as inclusive CRAM container numbers, starting at 0 and ending 1 less than the number of containers reported by <b>-q</b>. For example <b>-r &quot;#:0-9&quot;</b> is the first 10 CRAM containers of data.</p> <p>All range types filter data in as fast a manner as possible, using operating system read/write loops where appropriate.</p>  </dd> 
<dt><b>-p </b><i>A/B</i></dt> 
<dd>[CRAM only] Filter the CRAM file using a specific fraction. The file is split into B approximately equal parts and returns element A where A is between 1 and B inclusive. If there are more parts specified than CRAM containers then some of the output will be empty CRAMs. <p>This can also be combined with the range option above to operate of parts of that range. For example <b>-r chr2 -p 1/10</b> returns the first 1/10th of data aligned against chromosome 2.</p>  </dd> 
<dt><b>-f</b></dt> 
<dd>[CRAM only] Enable fast mode. When filtering by chromosome range with <b>-r</b> we normally do careful recoding of any containers that overlap the start and end of the range so the record count precisely matches that returned by a <b>samtools view</b> equivalent. Fast mode does no filtering, so may return additional alignments in the same container but outside of the requested region.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>o</dt> 
<dd>Extract a specific chromosome from a CRAM file, outputting to a new CRAM.  <pre>samtools cat -o chr10.cram -r chr10 in.cram
    </pre>   </dd> 
<dt>o</dt> 
<dd>Split a CRAM file up into separate files, each containing at most 123 containers.  <pre>set -- $(samtools cat -q in.cram); nc=$2; s=0
while [ $s -lt $nc ]
do
    e=`expr $s + 123`
    if [ $e -ge $nc ]
    then
        e=$nc
    fi
    r=&quot;$s-`expr $e - 1`&quot;; echo $r
    fn=/tmp/_part-`printf &quot;%08d&quot; $s`.cram
    samtools cat -o $fn in.cram -r &quot;#:$r&quot;
    s=$e
done
    </pre>   </dd> 
<dt>o</dt> 
<dd>Split any unaligned data from a (potentially aligned) CRAM file into 10 approximately equal sized pieces.  <pre>for i in `seq 1 10`
do
   samtools cat in.cram -r &quot;*&quot; -p $i/10 -o part-`printf &quot;%02d&quot; $i`.cram
done
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute. Updated for CRAM by James Bonfield (also Sanger Institute).</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
