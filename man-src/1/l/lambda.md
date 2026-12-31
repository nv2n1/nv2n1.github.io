---

title: "lambda(1)"
name: "lambda"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lambda/"
description: "lambda – the Local Aligner for Massive Biological DatA"
---

<p>lambda – the Local Aligner for Massive Biological DatA</p> <h2>SYNOPSIS</h2>
<pre><code>lambda [OPTIONS] -q QUERY.fasta -d DATABASE.fasta [-o output.m8]</code></pre><h2>DESCRIPTION</h2>
<p>Lambda is a local aligner optimized for many query sequences and searches in protein space. It is compatible to BLAST, but much faster than BLAST and many other comparable tools.</p>
<p>Detailed information is available in the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-hh</b>, <b>--full-help</b></dt> 
<dd>Display the help message with advanced options.</dd> 
<dt><b>--version-check</b> <i>BOOL</i></dt> 
<dd>Turn this option off to disable version update notifications of the application. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>1</i>.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>--copyright</b></dt> 
<dd>Display long copyright information.</dd> 
<dt><b>-v</b>, <b>--verbosity</b> <i>INTEGER</i></dt> 
<dd>Display more/less diagnostic output during operation: 0 [only errors]; 1 [default]; 2 [+run-time, options and statistics]. In range [0..2]. Default: <i>1</i>.</dd>
</dl> <h3>Input Options:</h3>
<dl> 
<dt><b>-q</b>, <b>--query</b> <i>INPUT_FILE</i></dt> 
<dd>Query sequences. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-d</b>, <b>--database</b> <i>INPUT_FILE</i></dt> 
<dd>Path to original database sequences (a precomputed index with .sa or .fm needs to exist!). Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-di</b>, <b>--db-index-type</b> <i>STRING</i></dt> 
<dd>database index is in this format. One of <i>sa</i> and <i>fm</i>. Default: <i>fm</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>File to hold reports on hits (.m* are blastall -m* formats; .m8 is tab-seperated, .m9 is tab-seperated with with comments, .m0 is pairwise format). Valid filetypes are: <i>.sam[.*]</i>, <i>.m9[.*]</i>, <i>.m8[.*]</i>, <i>.m0[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression. Default: <i>output.m8</i>.</dd> 
<dt><b>-oc</b>, <b>--output-columns</b> <i>STRING</i></dt> 
<dd>Print specified column combination and/or order (.m8 and .m9 outputs only); call -oc help for more details. Default: <i>std</i>.</dd> 
<dt><b>-id</b>, <b>--percent-identity</b> <i>INTEGER</i></dt> 
<dd>Output only matches above this threshold (checked before e-value check). In range [0..100]. Default: <i>0</i>.</dd> 
<dt><b>-e</b>, <b>--e-value</b> <i>DOUBLE</i></dt> 
<dd>Output only matches that score below this threshold. In range [0..inf]. Default: <i>0.1</i>.</dd> 
<dt><b>-nm</b>, <b>--num-matches</b> <i>INTEGER</i></dt> 
<dd>Print at most this number of matches per query. In range [1..inf]. Default: <i>500</i>.</dd> 
<dt><b>--sam-with-refheader</b> <i>STRING</i></dt> 
<dd>BAM files require all subject names to be written to the header. For SAM this is not required, so Lambda does not automatically do it to save space (especially for protein database this is a lot!). If you still want them with SAM, e.g. for better BAM compatibility, use this option. One of <i>on</i> and <i>off</i>. Default: <i>off</i>.</dd> 
<dt><b>--sam-bam-seq</b> <i>STRING</i></dt> 
<dd>Write matching DNA subsequence into SAM/BAM file (BLASTN). For BLASTX and TBLASTX the matching protein sequence is &quot;untranslated&quot; and positions retransformed to the original sequence. For BLASTP and TBLASTN there is no DNA sequence so a &quot;*&quot; is written to the SEQ column. The matching protein sequence can be written as an optional tag, see --sam-bam-tags. If set to uniq than the sequence is omitted iff it is identical to the previous match's subsequence. One of <i>always</i>, <i>uniq</i>, and <i>never</i>. Default: <i>uniq</i>.</dd> 
<dt><b>--sam-bam-tags</b> <i>STRING</i></dt> 
<dd>Write the specified optional columns to the SAM/BAM file. Call --sam-bam-tags help for more details. Default: <i>AS NM ZE ZI ZF</i>.</dd> 
<dt><b>--sam-bam-clip</b> <i>STRING</i></dt> 
<dd>Whether to hard-clip or soft-clip the regions beyond the local match. Soft-clipping retains the full sequence in the output file, but obviously uses more space. One of <i>hard</i> and <i>soft</i>. Default: <i>hard</i>.</dd>
</dl> <h3>General Options:</h3>
<dl> 
<dt><b>-t</b>, <b>--threads</b> <i>INTEGER</i></dt> 
<dd>number of threads to run concurrently.</dd> 
<dt><b>-qi</b>, <b>--query-index-type</b> <i>STRING</i></dt> 
<dd>controls double-indexing. One of <i>radix</i> and <i>none</i>. Default: <i>none</i>.</dd>
</dl> <h3>Alphabets and Translation:</h3>
<dl> 
<dt><b>-p</b>, <b>--program</b> <i>STRING</i></dt> 
<dd>Blast Operation Mode. One of <i>blastn</i>, <i>blastp</i>, <i>blastx</i>, <i>tblastn</i>, and <i>tblastx</i>. Default: <i>blastx</i>.</dd> 
<dt><b>-g</b>, <b>--genetic-code</b> <i>INTEGER</i></dt> 
<dd>The translation table to use for nucl -&gt; amino acid translation(not for BlastN, BlastP). See https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?mode=c for ids (default is generic). Six frames are generated. Default: <i>1</i>.</dd> 
<dt><b>-ar</b>, <b>--alphabet-reduction</b> <i>STRING</i></dt> 
<dd>Alphabet Reduction for seeding phase (ignored for BLASTN). One of <i>none</i> and <i>murphy10</i>. Default: <i>murphy10</i>.</dd>
</dl> <h3>Seeding / Filtration:</h3>
<dl> 
<dt><b>-sl</b>, <b>--seed-length</b> <i>INTEGER</i></dt> 
<dd>Length of the seeds (default = 14 for BLASTN). Default: <i>10</i>.</dd> 
<dt><b>-so</b>, <b>--seed-offset</b> <i>INTEGER</i></dt> 
<dd>Offset for seeding (if unset = seed-length, non-overlapping; default = 5 for BLASTN). Default: <i>10</i>.</dd> 
<dt><b>-sd</b>, <b>--seed-delta</b> <i>INTEGER</i></dt> 
<dd>maximum seed distance. Default: <i>1</i>.</dd>
</dl> <h3>Miscellaneous Heuristics:</h3>
<dl> 
<dt><b>-ps</b>, <b>--pre-scoring</b> <i>INTEGER</i></dt> 
<dd>evaluate score of a region NUM times the size of the seed before extension (0 -&gt; no pre-scoring, 1 -&gt; evaluate seed, n-&gt; area around seed, as well; default = 1 if no reduction is used). In range [1..inf]. Default: <i>2</i>.</dd> 
<dt><b>-pt</b>, <b>--pre-scoring-threshold</b> <i>DOUBLE</i></dt> 
<dd>minimum average score per position in pre-scoring region. Default: <i>2</i>.</dd> 
<dt><b>-pd</b>, <b>--filter-putative-duplicates</b> <i>STRING</i></dt> 
<dd>filter hits that will likely duplicate a match already found. One of <i>on</i> and <i>off</i>. Default: <i>on</i>.</dd> 
<dt><b>-pa</b>, <b>--filter-putative-abundant</b> <i>STRING</i></dt> 
<dd>If the maximum number of matches per query are found already, stop searching if the remaining realm looks unfeasable. One of <i>on</i> and <i>off</i>. Default: <i>on</i>.</dd>
</dl> <h3>Scoring:</h3>
<dl> 
<dt><b>-sc</b>, <b>--scoring-scheme</b> <i>INTEGER</i></dt> 
<dd>use '45' for Blosum45; '62' for Blosum62 (default); '80' for Blosum80; [ignored for BlastN] Default: <i>62</i>.</dd> 
<dt><b>-ge</b>, <b>--score-gap</b> <i>INTEGER</i></dt> 
<dd>Score per gap character (default = -2 for BLASTN). Default: <i>-1</i>.</dd> 
<dt><b>-go</b>, <b>--score-gap-open</b> <i>INTEGER</i></dt> 
<dd>Additional cost for opening gap (default = -5 for BLASTN). Default: <i>-11</i>.</dd> 
<dt><b>-ma</b>, <b>--score-match</b> <i>INTEGER</i></dt> 
<dd>Match score [only BLASTN]) Default: <i>2</i>.</dd> 
<dt><b>-mi</b>, <b>--score-mismatch</b> <i>INTEGER</i></dt> 
<dd>Mismatch score [only BLASTN] Default: <i>-3</i>.</dd>
</dl> <h3>Extension:</h3>
<dl> 
<dt><b>-x</b>, <b>--x-drop</b> <i>INTEGER</i></dt> 
<dd>Stop Banded extension if score x below the maximum seen (-1 means no xdrop). In range [-1..inf]. Default: <i>30</i>.</dd> 
<dt><b>-b</b>, <b>--band</b> <i>INTEGER</i></dt> 
<dd>Size of the DP-band used in extension (-3 means log2 of query length; -2 means sqrt of query length; -1 means full dp; n means band of size 2n+1) In range [-3..inf]. Default: <i>-3</i>.</dd>
</dl> <h2>TUNING</h2>
<p>Tuning the seeding parameters and (de)activating alphabet reduction has a strong influence on both speed and sensitivity. We recommend the following alternative profiles for protein searches:</p>
<p>fast (high similarity): -ar none -sl 7 -sd 0</p>
<p>sensitive (lower similarity): -so 5</p>
<p>For further information see the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p> <h2>LEGAL</h2>
<p><b>lambda Copyright:</b> 2013-2017 Hannes Hauswedell, released under the GNU GPL v3 (or later); 2016-2017 Knut Reinert and Freie Universität Berlin, released under the 3-clause-BSDL <br/> <b>SeqAn Copyright:</b> 2006-2026 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite:</b> Hauswedell et al (2014); doi: 10.1093/bioinformatics/btu439 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
