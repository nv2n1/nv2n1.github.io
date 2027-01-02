---
title: "MSPCollect(1)"
name: "mspcollect"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mspcollect/"
description: "MSPCollect – convert a BLAST output into an MSP file"
---

<p>MSPCollect – convert a BLAST output into an MSP file</p> <h2>SYNOPSIS</h2>
<pre><code>MSPCollect BLAST_output_file &gt; name_of_your_MSP_file</code></pre><h2>DESCRIPTION</h2>
<p>Tool which converts a BLAST output into an MSP file, which is used by the repeatmasker-recon as input. In the MSP file, each MSP that BLAST reports is turned into a one-line summary in the following format:</p>
<dl> 
 
<dd>score %iden start end query_name start end subject_name</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
 
<dd>zless /usr/share/doc/repeatmasker-recon/00README.gz</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
