---
title: "msa_view(1)"
name: "msa_view"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msa_view/"
description: "msa_view – Provides various kinds of \"views\" of one or more multiple"
---

<p>msa_view – Provides various kinds of &quot;views&quot; of one or more multiple</p> <h2>DESCRIPTION</h2>
<p>Provides various kinds of &quot;views&quot; of one or more multiple alignments. Can extract a sub-alignment from an alignment (by row or by column) or combine several alignments into one. Also can extract the sufficient statistics for phylogenetic analysis from an alignment, optionally accounting for site categories that are defined by an auxiliary annotations file. Supports various other functions, including gap stripping, column randomization, and reordering of sequences. Capable of reading and writing in a few common formats. Can be used for file conversion (by default, output is the entire input alignment).</p> <h2>EXAMPLE</h2>
<p>(See below for more details on options)</p>
<p>1. Convert alignment formats (default input and output is FASTA)</p>
<dl> 
 
<dd>msa_view myfile.fa <b>--out-format</b> PHYLIP &gt; myfile.ph</dd> 
 
<dd>msa_view myfile2.raw <b>--in-format</b> MPM &gt; myfile2.fa</dd>
</dl>
<p>2. Obtain a sub-alignment by position, using the coordinate frame of the first sequence in the alignment.</p>
<dl> 
 
<dd>msa_view myfile.fa <b>--start</b> 1234 <b>--end</b> 5678 <b>--refidx</b> 1 &gt; mysub.fa</dd>
</dl>
<p>3. Obtain a sub-alignment by sequence.</p>
<dl> 
 
<dd>msa_view myfile.fa <b>--seqs</b> 1,4,5 &gt; seqs145.fa</dd> 
 
<dd>msa_view myfile.fa <b>--seqs</b> 1,4,5 <b>--exclude</b> &gt; seqs236.fa</dd>
</dl>
<p>(can also specify sequences by name, e.g., <b>--seqs</b> cow,rat,pig)</p>
<p>4. Concatenate alignments.</p>
<dl> 
 
<dd>msa_view <b>--aggregate</b> human,mouse,rat myf1.fa myf2.fa myf3.fa &gt; concat.fa</dd>
</dl>
<p>(source alignments may have different subsets of sequences and may use different sequence orders; here, human,mouse,rat defines full set and order in output alignment)</p>
<p>5. Extract sufficient statistics from a FASTA file.</p>
<dl> 
 
<dd>msa_view myfile.fa <b>--out-format</b> SS &gt; myfile.ss</dd>
</dl>
<p>6. Extract sufficient statistics from a MAF file for a complete human chromosome. (Can be used by phyloFit.)</p>
<dl> 
 
<dd>msa_view chr1.maf <b>--out-format</b> SS &gt; chr1.ss</dd>
</dl>
<p>7. As in (6), but include information about regions of the reference sequence not present in the MAF file, and include a representation of the order in which alignment columns occur (needed by programs such as phastCons or exoniphy).</p>
<dl> 
 
<dd>msa_view chr1.maf <b>--refseq</b> chr1.fa <b>--out-format</b> SS &gt; chr1.ordered.ss</dd>
</dl>
<p>8. As in (6), but collect statistics for pairs of adjacent sites (can be used by phyloFit to estimate a dinucleotide model).</p>
<dl> 
 
<dd>msa_view chr1.maf <b>--out-format</b> SS <b>--tuple-size</b> 2 &gt; chr1.pairs.ss</dd>
</dl>
<p>9. Pool sufficient statistics from several human chromosomes.</p>
<dl> 
 
<dd>msa_view <b>--aggregate</b> human,mouse,rat <b>--out-format</b> SS chr1.ss chr2.ss chr3.ss &gt; chr123.ss</dd>
</dl>
<p>10. Extract separate sufficient statistics for the three codon positions, as defined by annotations in a GFF file.</p>
<dl> 
 
<dd>msa_view chr1.maf <b>--features</b> chr22.gff <b>--catmap</b> &quot;NCATS = 3; CDS 1-3&quot; <b>--out-format</b> SS &gt; chr22.pos.ss</dd>
</dl>
<p>11. As in (10), but re-orient genes on - strand so that stats reflect + strand. Assume genes are defined by tag &quot;transcript_id&quot;.</p>
<dl> 
 
<dd>msa_view chr1.maf <b>--features</b> chr22.gff <b>--catmap</b> &quot;NCATS = 3; CDS 1-3&quot; <b>--reverse-groups</b> transcript_id <b>--out-format</b> SS &gt; chr22.pos.ss</dd>
</dl> <h2>OPTIONS</h2> <h3>Obtaining sub-alignments and combining alignments</h3>
<p><b>--start</b>, <b>-s</b> &lt;start_col&gt;</p>
<dl> 
 
<dd>Starting column of sub-alignment (indexing starts with 1). Default is 1. Note that coordinates use the frame of reference of the entire alignment unless <b>--refidx</b> 1 is specified.</dd>
</dl>
<p><b>--end</b>, <b>-e</b> &lt;end_col&gt;</p>
<dl> 
<dt>Ending column of sub-alignment.</dt> 
<dd>Default is length of</dd> 
<dt>alignment.</dt> 
<dd>Note that coordinates use the frame of reference</dd>
<dd>of the entire alignment unless <b>--refidx</b> 1 is specified.</dd></dl>
<p><b>--seqs</b>, <b>-l</b> &lt;seq_list&gt; Comma-separated list of sequences to include (default) exclude (if <b>--exclude</b>). Indicate by sequence number or name (numbering starts with 1 and is evaluated *after* <b>--order</b> is applied).</p>
<p><b>--exclude</b>, <b>-x</b></p>
<dl> 
 
<dd>Exclude rather than include specified sequences.</dd>
</dl>
<p><b>--refidx</b>, <b>-r</b> &lt;ref_seq&gt;</p>
<dl> 
<dt>Index of reference sequence for coordinates.</dt> 
<dd>Use 0 to</dd>
<dd>indicate the coordinate system of the alignment as a whole (this is the default).</dd></dl>
<p><b>--aggregate</b>, <b>-A</b> &lt;name_list&gt;</p>
<dl> 
 
<dd>(Not compatible with <b>--start</b> or <b>--end</b>) Create an aggregate alignment from a set of alignment files, by concatenating individual alignments. If used with <b>--out-format</b> SS and <b>--unordered-ss</b>, the aggregate alignment will never be created explicitly (recommended for large data sets). The argument &lt;name_list&gt; must be a list of sequence names, including all names in all specified alignments (missing sequences will be replaced by rows of missing data). The standard &lt;msa_fname&gt; argument should be replaced with a list of (whitespaceseparated) file names.</dd>
</dl>
<p><b>--split-all</b>, <b>-X</b> &lt;filename root&gt;</p>
<dl> 
 
<dd>Split output alignment into separate fasta files by species. File naming convention is filename_root.species.fa. If used with <b>--gap-strip</b>, gap characters will be stripped from all output files. In this case, '--gap-strip &lt;s&gt;' should NOT be used (ALL or ANY should both work fine).</dd>
</dl> <h3>File formats, gap stripping, reordering, etc.</h3>
<p><b>--in-format</b>, <b>-i</b> PHYLIP|FASTA|MPM|MAF|SS</p>
<dl> 
<dt>(Default is to guess format from file contents).</dt> 
<dd>Input file</dd> 
<dt>format.</dt> 
<dd>FASTA is as usual. PHYLIP is compatible with the formats</dd> 
<dt>used in the PHYLIP and PAML packages.</dt> 
<dd>MPM is the format used by the</dd>
<dd>MultiPipMaker aligner and some other of Webb Miller's older tools. MAF (&quot;Multiple Alignment Format&quot;) is used by MULTIZ/TBA and the UCSC Genome Browser. SS is a simple format describing the sufficient statistics for phylogenetic inference (distinct columns or tuple of columns and their counts). Use <b>--out-format</b> SS with <b>--in-format</b> MAF for best efficiency (explicit alignment is never created). Also, use <b>--unordered-ss</b> if possible.</dd></dl>
<p><b>--out-format</b>, <b>-o</b> PHYLIP|FASTA|MPM|SS (Default FASTA) Output file format.</p>
<p><b>--alphabet</b>, <b>-a</b> &lt;alphabet_string&gt;</p>
<dl> 
<dt>Use the specified alphabet (default &quot;ACGT&quot;).</dt> 
<dd>In addition,</dd>
<dd>'-' characters are assumed to represent alignment gaps, and '*' and 'N' characters are allowed for missing data. Alphabetical letters not in the alphabet will be converted to 'N's upon input. This option is ignored with SS input (alphabet specified within SS files.)</dd></dl>
<p><b>--soft-masked</b>, <b>-f</b></p>
<dl> 
 
<dd>Implies <b>--alphabet</b> 'ACGTNacgtn', useful for soft-masked sequences.</dd>
</dl>
<p><b>--unmask</b>, <b>-u</b></p>
<dl> 
 
<dd>Remove soft-masking; convert to uppercase.</dd>
</dl>
<p><b>--pretty</b>, <b>-P</b> Pretty-print alignment (use '.' when character matches corresponding character in first sequence). Ignored if <b>--out-format</b> SS is selected.</p>
<p><b>--gap-strip</b>, <b>-G</b> ALL|ANY|&lt;s&gt; Strip columns containing all gaps, any gaps, or a gap in the specified sequence (&lt;s&gt;). Indexing starts at one and refers to the list *after* any sequences have been added or subtracted (via <b>--seqs</b> and <b>--exclude</b> or <b>--order</b>).</p>
<p><b>--collapse-missing</b>, <b>-p</b></p>
<dl> 
 
<dd>(For use with <b>-o</b> SS) Convert all missing-data characters and gaps to &quot;*&quot; characters. Can be used to make sufficient statistics more compact, which can improve the performance of phyloFit (all missing data and gap characters are typically treated the same by phyloFit anyway).</dd>
</dl>
<p><b>--mark-missing</b>, <b>-K</b> &lt;maxlen&gt; Convert all gaps of length greater than &lt;maxlen&gt; to &quot;*&quot; characters. If <b>--refidx</b> is specified (with a positive index), gaps in the designated reference sequence will not be altered. This is a useful heuristic for distinguishing between microindels and regions of missing data (e.g., due to large-scale indels, incomplete assemblies, or highly diverged sequences).</p>
<p><b>--missing-as-indels</b>, <b>-m</b></p>
<dl> 
 
<dd>Convert all missing data characters (Ns and *s) to gap characters, except for Ns in a reference sequence specified by <b>--refidx</b>, which will be replaced by randomly selected nucleotides. (This allows the coordinate frame for the reference sequence to be maintained; this option is only recommended if such Ns are rare.) If <b>--refidx</b> is not used, all Ns will be replaced by gaps. You may want to use <b>--gap-strip</b> ALL with this option.</dd>
</dl>
<p><b>--order</b>, <b>-O</b> &lt;name_list&gt; Change order of rows in alignment to match sequence names specified in name_list. If a name appears in name_list but not in the alignment, a row of gaps will be inserted. This option is applied to the alignment *before* <b>--seqs</b>, <b>--refidx</b>, and <b>--gap-strip</b> are applied.</p>
<p><b>--reverse-complement</b>, <b>-V</b></p>
<dl> 
 
<dd>Reverse complement output alignment.</dd>
</dl>
<p><b>--randomize</b>, <b>-R</b> Randomly permute the columns of the source alignment (done *before* taking sub-alignment). Requires an ordered representation of the alignment (careful using with <b>--in-format</b> SS|MAF <b>--</b> will create full alignment from sufficient statistics).</p>
<p><b>--fill-Ns</b>, <b>-N</b> &lt;s:b-e&gt;</p>
<dl> 
 
<dd>Fill sequence no. &lt;s&gt; with Ns, from &lt;b&gt; to &lt;e&gt;. Applied before <b>--start</b>, <b>--end</b>, <b>--seqs</b>, <b>--gap-strip</b>, but after <b>--order</b>. Coordinate frame depends on <b>--refidx</b>. Can be used multiple times.</dd>
</dl>
<p><b>--summary-only</b> <b>-S</b> Report only summary statistics, rather than complete alignment. Statistics are for alignment that would otherwise be output (i.e., after other options have been applied).</p>
<p><b>--window-summary</b>, <b>-w</b> &lt;win_size&gt; Like <b>-S</b>, but output summary statistics for non-overlapping windows of the specified size. (Sufficient statistics)</p>
<p><b>--tuple-size</b>, <b>-T</b> &lt;tup_size&gt; (For use with <b>--out-format</b> SS). Represent an alignment in terms of tuples of columns of the designated size. Useful</p>
<dl> 
 
<dd>with context-dependent phylogenetic models.</dd>
</dl>
<p><b>--unordered-ss</b>, <b>-z</b></p>
<dl> 
<dt>(For use with <b>--out-format</b> SS).</dt> 
<dd>Suppress the portion of the</dd>
<dd>sufficient statistics concerned with the order in which columns appear. Useful for analyses for which order is unimportant. (MAF input)</dd></dl>
<p><b>--refseq</b>, <b>-M</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Read the complete text of the reference sequence from &lt;fname&gt; (FASTA format) and combine it with the contents of the MAF file to produce a complete, ordered representation of the alignment (unaligned regions will be represented by gaps). Best used with <b>--out-format</b> SS. The reference sequence of the MAF file is assumed to be the one that appears first in each block.</dd>
</dl>
<p><b>--keep-overlapping</b>, <b>-k</b></p>
<dl> 
 
<dd>Keep blocks in MAF that have overlapping coordinates in the reference (1st) sequence (by default, only the first one is kept). Useful in extracting unordered stats from a jumbled collection of MAF blocks (e.g., output of Jim Kent's mafFrags program). Cannot be used with <b>--refseq</b>, <b>--features</b>, or</dd>
</dl>
<p><b>--cats-cycle</b>. (Site categories: all options require <b>--out-format</b> SS)</p>
<p><b>--features</b>, <b>-g</b> &lt;gff_fname&gt;</p>
<dl> 
 
<dd>(Requires <b>--catmap</b>) Read sequence annotations from the specified file (GFF) and label the columns of the alignment accordingly. Note: UCSC BED and genepred formats are now recognized as well.</dd>
</dl>
<p><b>--catmap</b>, <b>-c</b> &lt;fname&gt;|&lt;string&gt;</p>
<dl> 
 
<dd>(optionally use with <b>--features</b>) Mapping of feature types to category numbers. Can either give a filename or an &quot;inline&quot; description of a simple category map, e.g., <b>--catmap</b> &quot;NCATS = 3 ; CDS 1-3&quot; or <b>--catmap</b> &quot;NCATS = 1 ; UTR 1&quot;.</dd>
</dl>
<p><b>--cats-cycle</b>, <b>-Y</b> &lt;cycle_size&gt; (alternative to <b>--features</b> and <b>--catmap</b>) Assign site categories in cycles of the specified size, e.g., as 1,2,3,...,1,2,3 (for cycle_size == 3). Useful for in-frame coding sequence, or to partition a data set into nonoverlapping tuples of columns (use with <b>--do-cats</b>).</p>
<p><b>--do-cats</b>, <b>-C</b> &lt;cat_list&gt;</p>
<dl> 
<dt>(For use with <b>--features</b> or <b>--cats-cycle</b>)</dt> 
<dd>Obtain</dd>
<dd>sufficient statistics only for the specified categories (comma-delimited list, by number).</dd></dl>
<p><b>--codons</b>, <b>-D</b> Extract sufficient statistics for in-frame codons. Implies <b>--tuple-size</b> 3 <b>--cats-cycle</b> 3 <b>--do-cats</b> 3. Not appropriate</p>
<dl> 
 
<dd>for use with <b>--features</b>/--catmap.</dd>
</dl>
<p><b>--reverse-groups</b>, <b>-W</b> &lt;tag&gt;</p>
<dl> 
 
<dd>(For use with <b>--features</b>) Group features by &lt;tag&gt; (e.g., &quot;transcript_id&quot; or &quot;exon_id&quot;) and reverse complement segments of the alignment corresponding to groups on the reverse strand. Groups must be non-overlapping (see refeature <b>--unique</b>). Useful when extracting sufficient statistics for strand-specific site categories (e.g., codon positions).</dd>
</dl>
<p><b>--4d</b>, <b>-4</b></p>
<dl> 
 
<dd>(For use with <b>--features</b>; assumes coding regions have feature type 'CDS') Extract sufficient statistics for fourfold degenerate synonymous sites. Implies <b>--out-format</b> SS <b>--unordered-stats</b> <b>--tuple-size</b> 3 <b>--reverse-groups</b> transcript_id.</dd>
</dl> <h2>Alignment cleaning</h2>
<p><b>--clean-coding</b>, <b>-L</b> &lt;seqname&gt;</p>
<dl> 
 
<dd>Clean an alignment of coding sequences with respect to a named reference sequence. Removes sites with gaps and blocks of gapless sites smaller than 10 codons in length, ensures everything is in-frame wrt reference sequence, prohibits in-frame stop codons. Reference sequence must begin with a start codon and end with a stop codon.</dd>
</dl>
<p><b>--clean-indels</b>, <b>-I</b> &lt;nseqs&gt;</p>
<dl> 
<dt>Clean an alignment with special attention to indels.</dt> 
<dd>Sites</dd>
<dd>with fewer than &lt;nseqs&gt; bases are removed; bases adjacent to indels, and short gapless subsequences, are replaced with Ns. If used with <b>--tuple-size</b>, then &lt;tup_size&gt;-1 columns of Ns will be retained between columns not adjacent in the original alignment. Frame is not considered.</dd></dl> <h3>Other</h3>
<p><b>--help</b>, <b>-h</b> Print this help message.</p>
