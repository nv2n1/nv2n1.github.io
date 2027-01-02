---
title: "flattenGTF(1)"
name: "flattengtf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flattengtf/"
description: "flattenGTF – toolkit for processing next-gen sequencing data"
---

<p>flattenGTF – toolkit for processing next-gen sequencing data</p> <h2>DESCRIPTION</h2>
<p>flattenGTF Version 2.0.4</p>
<dl> 
 
<dd>Flatten features included in a GTF annotation and save the modified annotation to a SAF format file.</dd>
</dl> <h3>Usage:</h3>
<dl> 
 
<dd>./flattenGTF [options] <b>-a</b> &lt;input_file&gt; <b>-o</b> &lt;output_file&gt;</dd>
</dl>
<p>## Mandatory arguments:</p>
<dl> 
<dt><b>-a</b> &lt;file&gt;</dt> 
<dd>Name of an annotation file in GTF/GFF format.</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>Name of output file.</dd>
</dl>
<p>## Optional arguments:</p>
<dl> 
<dt><b>-t</b> &lt;string&gt;</dt> 
<dd>Specify feature type in a GTF annotation. 'exon' by default. Features with the specified feature type are extracted from the annotation for processing.</dd> 
<dt><b>-g</b> &lt;string&gt;</dt> 
<dd>Specify attribute type in GTF annotation. 'gene_id' by default. This attribute type is used to group features into metafeatures.</dd> 
<dt><b>-C</b></dt> 
<dd>Merging overlapping exons into multiple non-overlapping exons but all the edges are kept.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Alexandre Mestiashvili for the Debian distribution and <br/> can be used for any other usage of the program.</p>
