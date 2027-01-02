---
title: "bref3(1)"
name: "bref3"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bref3/"
description: "Bref – Tool for compressing diploid reference VCF files for the Beagle program."
---

<p>Bref – Tool for compressing diploid reference VCF files for the Beagle program.</p>
 <h2>SYNOPSIS</h2>
<pre><code>java -jar /usr/share/beagle/bref.jar [vcf]
or
java -jar /usr/share/beagle/bref.jar [bref]</code></pre><h2>DESCRIPTION</h2>
<p>Bref is a tool for compressing diploid reference VCF files. <br/> Beagle performs genotype calling, genotype phasing, imputation of ungenotyped markers, and identity-by-descent segment detection. Genotypic imputation works on phased haplotypes using a Li and Stephens haplotype frequency model. Beagle also implements the Refined IBD algorithm for detecting homozygosity-by-descent (HBD) and identity-by-descent (IBD) segments.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>vcf</b>=<i>filename</i></dt> 
<dd>Creates a .bref file. <br/> Specifies a VCF file with phase, non-missing genotype data. If the VCF file is a text file, its filename should end in &quot;.vcf&quot;. If the VCF file is GZIP-compressed, its filename should end in &quot;.vcf.gz&quot;.</dd> 
<dt><b>bref</b>=<i>filename</i></dt> 
<dd>Prints a .vcf file to standard out. <br/> Specifies a binary reference file. The filename should end in &quot;.bref&quot;.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>https://faculty.washington.edu/browning/beagle/beagle.html</b></p> <h2>AUTHOR</h2>
<p>Beagle and Bref were written by Brian L. Browning.</p>
<p>This manual page was written by Dylan Aïssi &lt;bob.dybian@gmail.com&gt;, for the Debian project (but may be used by others).</p>
