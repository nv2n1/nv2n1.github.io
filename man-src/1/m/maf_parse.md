---
title: "maf_parse(1)"
name: "maf_parse"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maf_parse/"
description: "maf_parse – Reads a MAF file and perform various operations on it."
---

<p>maf_parse – Reads a MAF file and perform various operations on it.</p> <h2>DESCRIPTION</h2>
<p>Reads a MAF file and perform various operations on it. Performs parsing operations block-by-block whenever possible, rather than storing entire alignment in memory. Can extract a sub-alignment from an alignment (by row or by column). Can extract features given GFF, BED, or genepred file. Can also extract sub-features such as CDS1,2,3 or 4d sites. Can perform various functions such as gap stripping or re-ordering of sequences. Capable of reading and</p>
<dl> 
 
<dd>writing in a few common formats, but will not load input or output alignments into memory if output format is MAF.</dd>
</dl> <h2>OPTIONS</h2> <h3>Output format</h3>
<p><b>--out-format</b>, <b>-o</b> MAF|PHYLIP|FASTA|MPM|SS (Default MAF). Output file format. SS format is only available un-ordered. Note that some options, which involve reversing alignments based on strand, or stripping gaps, cannot be output in MAF format and use FASTA by default. Also note that when output format is not MAF, the entire output must be loaded into memory.</p>
<p><b>--pretty</b>, <b>-p</b></p>
<dl> 
 
<dd>Pretty-print alignment (use '.' when character matches corresponding character in first sequence). Ignored if <b>--out-format</b> SS is selected.</dd>
</dl> <h3>Obtaining sub-alignments and re-ordering rows</h3>
<p><b>--start</b>, <b>-s</b> &lt;start_col&gt; Start index of sub-alignment (indexing starts with 1). Coordinates are in terms of the reference sequence unless the <b>--no-refseq</b> option is used, in which case they are in terms of alignment columns. Default is 1.</p>
<p><b>--end</b>, <b>-e</b> &lt;end_col&gt; End index of sub-alignment. Default is length of alignment.</p>
<dl> 
 
<dd>Coordinates defined as in <b>--start</b> option, above.</dd>
</dl>
<p><b>--seqs</b>, <b>-l</b> &lt;seq_list&gt;</p>
<dl> 
 
<dd>Comma-separated list of sequences to include (default) exclude (if <b>--exclude</b>). Indicate by sequence number or name (numbering starts with 1 and is evaluated *after* <b>--order</b> is applied).</dd>
</dl>
<p><b>--exclude</b>, <b>-x</b> Exclude rather than include specified sequences.</p>
<p><b>--order</b>, <b>-O</b> &lt;name_list&gt;</p>
<dl> 
 
<dd>Change order of rows in alignment to match sequence names specified in name_list. The first name in the alignment becomes the reference sequence.</dd>
</dl>
<p><b>--no-refseq</b>, <b>-n</b> Do not assume first sequence in MAF is refseq. Instead, use coordinates given by absolute position in alignment (starting from 1).</p> <h3>Splitting into multiple MAFs by length</h3>
<p><b>--split</b>, <b>-S</b> length</p>
<dl> 
 
<dd>Split MAF into pieces by length, and puts output in outRootX.maf, where X=1,2,...,numPieces. outRoot can be modified with <b>--out-root</b>, and the minimum number of digits in X can be modified with <b>--out-root-digits</b>. Splits between blocks, so that each output file does not exceed specified length. By default, length is counted by distance spanned in alignment by refseq, unless <b>--no-refseq</b> is specified.</dd>
</dl>
<p><b>--out-root</b>, <b>-r</b> &lt;name&gt;</p>
<dl> 
 
<dd>Filename root for output files produced by <b>--split</b> (default &quot;maf_parse&quot;).</dd>
</dl>
<p><b>--out-root-digits</b>, <b>-d</b> &lt;numdigits&gt; (for use with <b>--split</b>). The minimum number of digits used to</p>
<dl> 
 
<dd>index each output file produced by split.</dd>
</dl> <h3>Extracting features from MAF</h3>
<p><b>--features</b>, <b>-g</b> &lt;fname&gt; Annotations file. May be GFF, BED, or genepred format.</p>
<dl> 
 
<dd>Coordinates assumed to be in frame of first sequence of alignment (reference sequence). By default, outputs subset of MAF which are labeled in annotations file. But can be used with <b>--by-category</b>, <b>--by-group</b>, and/or <b>--do-cats</b> to split MAF by annotation type. Or if used with <b>--mask-features</b>, is only used to determine regions to mask. Implies <b>--strip-i-lines</b>, <b>--strip-e-lines</b></dd>
</dl>
<p><b>--by-category</b>, <b>-L</b></p>
<dl> 
<dt>(Requires <b>--features</b>).</dt> 
<dd>Split by category, as defined by annotations file and (optionally) category map (see <b>--catmap</b>).</dd>
</dl>
<p><b>--do-cats</b>, <b>-C</b> &lt;cat_list&gt; (For use with <b>--by-category</b>) Output sub-alignments for only the specified categories.</p>
<p><b>--catmap</b>, <b>-c</b> &lt;fname&gt;|&lt;string&gt;</p>
<dl> 
 
<dd>(Optionally use with <b>--by-category</b>) Mapping of feature types to category numbers. Can either give a filename or an &quot;inline&quot; description of a simple category map, e.g.,</dd>
</dl>
<p><b>--catmap</b> &quot;NCATS = 3 ; CDS 1-3&quot; or</p>
<p><b>--catmap</b> &quot;NCATS = 1; UTR 1&quot;.</p>
<p><b>--by-group</b>, <b>-P</b> &lt;tag&gt; (Requires <b>--features</b>). Split by groups in annotation file, as defined by specified tag.</p> <h3>Masking by quality score</h3>
<p><b>--mask-bases</b>, <b>-b</b> &lt;qscore&gt; Mask all bases with quality score &lt;= n. Note that n is in the same units as displayed in the MAF (ranging from 0-9), and represents min(9, floor(PHRED_score/5)). Bases without any quality score will not be masked.</p>
<p><b>--masked-file</b>, <b>-m</b> &lt;filename&gt; (For use with <b>--mask-bases</b>). Write a file containing all the regions masked for low quality. The file will be in 0-based coordinates relative to the refseq, with an additional column giving the name of the species masked. Note that low-quality bases masked at alignment columns with a gap in the reference sequence may not be represented in the output file.</p>
<p><b>--mask-features</b> <b>-M</b> &lt;spec&gt; (Requires <b>--features</b>). Mask all bases annotated in features in the given species (can be a comma-delimited list of species). Note that</p>
<dl> 
 
<dd>coordinates are always in terms of refseq, even if a different species is being masked.</dd>
</dl> <h3>Other</h3>
<p><b>--strip-i-lines</b>, <b>-I</b></p>
<dl> 
 
<dd>Remove lines in MAF starting with i.</dd>
</dl>
<p><b>--strip-e-lines</b>, <b>-E</b> Remove lines in MAF starting with e.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Print this help message.</dd>
</dl>
