---
title: "sindex(1)"
name: "sindex"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sindex/"
description: "sindex indexes one or more seqfiles for future sequence retrievals by sfetch."
---

<dl> 
<dt>sindex - index a sequence database for sfetch</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>sindex [options] seqfile1 [seqfile2...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sindex</b> indexes one or more <i>seqfiles</i> for future sequence retrievals by <b>sfetch.</b> An SSI (&quot;squid sequence index&quot;) file is created in the same directory with the sequence files. By default, this file is called <i>&lt;seqfile&gt;.ssi.</i></p>

<p>If there is more than one sequence file on the command line, the SSI filename will be constructed from the last sequence file name. This may not be what you want; see the <i>-o</i> option to specify your own name for the SSI file.</p>

<p><i>sindex</i> is capable of indexing large files (&gt;2 GB) if optional LFS support has been enabled at compile-time. See INSTALL instructions that came with @PACKAGE@.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print brief help; includes version number and summary of all options, including expert options.  </dd> 
<dt><b>-o</b><i> &lt;ssi outfile&gt;</i></dt> 
<dd>Direct the SSI index to a file named <i>&lt;outfile&gt;.</i> By default, the SSI file would go to <i>&lt;seqfile&gt;.ssi.</i>  </dd>
</dl> <h2>EXPERT OPTIONS</h2>
<dl> 
<dt><b>--64</b></dt> 
<dd>Force the SSI file into 64-bit (large seqfile) mode, even if the seqfile is small. You don't want to do this unless you're debugging.  </dd> 
<dt><b>--external</b></dt> 
<dd>Force <i>sindex</i> to do its record sorting by external (on-disk) sorting. This is only useful for debugging, too.  </dd> 
<dt><b>--informat</b><i> &lt;s&gt;</i></dt> 
<dd>Specify that the sequence file is definitely in format <i>&lt;s&gt;;</i> blocks sequence file format autodetection. This is useful in automated pipelines, because it improves robustness (autodetection can occasionally go wrong on a perversely malformed file). Common examples include genbank, embl, gcg, pir, stockholm, clustal, msf, or phylip; see the printed documentation for a complete list of accepted format names.  </dd> 
<dt><b>--pfamseq</b></dt> 
<dd>A hack for Pfam; indexes a FASTA file that is known to have identifier lines in format &quot;&gt;[name] [accession] [optional description]&quot;. Normally only the sequence name would be indexed as a primary key in a FASTA SSI file, but this allows indexing both the name (as a primary key) and accession (as a secondary key).  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqsplit</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p>
 <h2>AUTHOR</h2>
<p>Biosquid and its documentation are Copyright (C) 1992-2003 HHMI/Washington University School of Medicine Freely distributed under the GNU General Public License (GPL) See COPYING in the source code distribution for more details, or contact me.</p>

<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
