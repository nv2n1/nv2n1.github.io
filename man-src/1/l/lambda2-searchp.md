---
title: "lambda2-searchp(1)"
name: "lambda2-searchp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lambda2-searchp/"
description: "lambda2_searchp – the Local Aligner for Massive Biological DatA"
---

<p>lambda2_searchp – the Local Aligner for Massive Biological DatA</p> <h2>SYNOPSIS</h2>
<pre><code>lambda2 searchp [OPTIONS] -q QUERY.fasta -i INDEX.lambda [-o output.m8]</code></pre><h2>DESCRIPTION</h2>
<p>Lambda is a local aligner optimized for many query sequences and searches in protein space. It is compatible to BLAST, but much faster than BLAST and many other comparable tools.</p>
<p>Detailed information is available in the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>-hh</b>, <b>--full-help</b></dt> 
<dd>Display the help message with advanced options.</dd> 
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
<dt><b>-a</b>, <b>--input-alphabet</b> <i>STRING</i></dt> 
<dd>Alphabet of the query sequences (specify to override auto-detection). Dna sequences will be translated. One of <i>auto</i>, <i>dna5</i>, and <i>aminoacid</i>. Default: <i>auto</i>.</dd> 
<dt><b>-g</b>, <b>--genetic-code</b> <i>INTEGER</i></dt> 
<dd>The translation table to use if input is Dna. See https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?mode=c for ids. Default is to use the same table that was used for the index or 1/CANONICAL if the index was not translated. Default: <i>0</i>.</dd> 
<dt><b>-i</b>, <b>--index</b> <i>INPUT_DIRECTORY</i></dt> 
<dd>The database index (created by the 'lambda mkindexp' command). Valid filetype is: <i>.lambda</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>File to hold reports on hits (.m* are blastall -m* formats; .m8 is tab-separated, .m9 is tab-separated with with comments, .m0 is pairwise format). Valid filetypes are: <i>.sam[.*]</i>, <i>.m9[.*]</i>, <i>.m8[.*]</i>, <i>.m0[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression. Default: <i>output.m8</i>.</dd> 
<dt><b>--output-columns</b> <i>STRING</i></dt> 
<dd>Print specified column combination and/or order (.m8 and .m9 outputs only); call -oc help for more details. Default: <i>std</i>.</dd> 
<dt><b>--percent-identity</b> <i>INTEGER</i></dt> 
<dd>Output only matches above this threshold (checked before e-value check). In range [0..100]. Default: <i>0</i>.</dd> 
<dt><b>-e</b>, <b>--e-value</b> <i>DOUBLE</i></dt> 
<dd>Output only matches that score below this threshold. In range [0..100]. Default: <i>1e-04</i>.</dd> 
<dt><b>--bit-score</b> <i>DOUBLE</i></dt> 
<dd>Output only matches that score above this threshold. In range [0..1000]. Default: <i>0</i>.</dd> 
<dt><b>-n</b>, <b>--num-matches</b> <i>INTEGER</i></dt> 
<dd>Print at most this number of matches per query. In range [1..10000]. Default: <i>256</i>.</dd> 
<dt><b>--sam-with-refheader</b> <i>BOOL</i></dt> 
<dd>BAM files require all subject names to be written to the header. For SAM this is not required, so Lambda does not automatically do it to save space (especially for protein database this is a lot!). If you still want them with SAM, e.g. for better BAM compatibility, use this option. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>off</i>.</dd> 
<dt><b>--sam-bam-seq</b> <i>STRING</i></dt> 
<dd>For BLASTX and TBLASTX the matching protein sequence is &quot;untranslated&quot; and positions retransformed to the original sequence. For BLASTP and TBLASTN there is no DNA sequence so a &quot;*&quot; is written to the SEQ column. The matching protein sequence can be written as an optional tag, see --sam-bam-tags. If set to uniq than the sequence is omitted iff it is identical to the previous match's subsequence. One of <i>always</i>, <i>uniq</i>, and <i>never</i>. Default: <i>uniq</i>.</dd> 
<dt><b>--sam-bam-tags</b> <i>STRING</i></dt> 
<dd>Write the specified optional columns to the SAM/BAM file. Call --sam-bam-tags help for more details. Default: <i>AS NM ae ai qf</i>.</dd> 
<dt><b>--sam-bam-clip</b> <i>STRING</i></dt> 
<dd>Whether to hard-clip or soft-clip the regions beyond the local match. Soft-clipping retains the full sequence in the output file, but obviously uses more space. One of <i>hard</i> and <i>soft</i>. Default: <i>hard</i>.</dd>
</dl> <h3>General Options:</h3>
<dl> 
<dt><b>-t</b>, <b>--threads</b> <i>INTEGER</i></dt> 
<dd>number of threads to run concurrently. Default: autodetected.</dd>
</dl> <h3>Seeding / Filtration:</h3>
<dl> 
<dt><b>--adaptive-seeding</b> <i>BOOL</i></dt> 
<dd>Grow the seed if it has too many hits (low complexity filter). One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd> 
<dt><b>--seed-length</b> <i>INTEGER</i></dt> 
<dd>Length of the seeds. In range [3..50]. Default: <i>10</i>.</dd> 
<dt><b>--seed-offset</b> <i>INTEGER</i></dt> 
<dd>Offset for seeding (if unset = seed-length/2). In range [1..50]. Default: <i>5</i>.</dd> 
<dt><b>--seed-delta</b> <i>INTEGER</i></dt> 
<dd>maximum seed distance. In range [0..1]. Default: <i>1</i>.</dd> 
<dt><b>--seed-delta-increases-length</b> <i>BOOL</i></dt> 
<dd>Seed delta increases the min. seed length (for affected seeds). One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>off</i>.</dd> 
<dt><b>--seed-half-exact</b> <i>BOOL</i></dt> 
<dd>Allow errors only in second half of seed. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd>
</dl> <h3>Miscellaneous Heuristics:</h3>
<dl> 
<dt><b>--pre-scoring</b> <i>INTEGER</i></dt> 
<dd>evaluate score of a region NUM times the size of the seed before extension (0 -&gt; no pre-scoring, 1 -&gt; evaluate seed, n-&gt; area around seed, as well; default = 1 if no reduction is used). In range [1..10]. Default: <i>2</i>.</dd> 
<dt><b>--pre-scoring-threshold</b> <i>DOUBLE</i></dt> 
<dd>minimum average score per position in pre-scoring region. In range [0..20]. Default: <i>2</i>.</dd> 
<dt><b>--filter-putative-duplicates</b> <i>BOOL</i></dt> 
<dd>filter hits that will likely duplicate a match already found. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd> 
<dt><b>--filter-putative-abundant</b> <i>BOOL</i></dt> 
<dd>If the maximum number of matches per query are found already, stop searching if the remaining realm looks unfeasible. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd> 
<dt><b>--merge-putative-siblings</b> <i>BOOL</i></dt> 
<dd>Merge seed from one region, stop searching if the remaining realm looks unfeasable. One of <i>1</i>, <i>ON</i>, <i>TRUE</i>, <i>T</i>, <i>YES</i>, <i>0</i>, <i>OFF</i>, <i>FALSE</i>, <i>F</i>, and <i>NO</i>. Default: <i>on</i>.</dd>
</dl> <h3>Scoring:</h3>
<dl> 
<dt><b>-s</b>, <b>--scoring-scheme</b> <i>INTEGER</i></dt> 
<dd>use '45' for Blosum45; '62' for Blosum62 (default); '80' for Blosum80. Default: <i>62</i>.</dd> 
<dt><b>--score-gap</b> <i>INTEGER</i></dt> 
<dd>Score per gap character. In range [-1000..1000]. Default: <i>-1</i>.</dd> 
<dt><b>--score-gap-open</b> <i>INTEGER</i></dt> 
<dd>Additional cost for opening gap. In range [-1000..1000]. Default: <i>-11</i>.</dd>
</dl> <h3>Extension:</h3>
<dl> 
<dt><b>-x</b>, <b>--x-drop</b> <i>INTEGER</i></dt> 
<dd>Stop Banded extension if score x below the maximum seen (-1 means no xdrop). In range [-1..1000]. Default: <i>30</i>.</dd> 
<dt><b>-b</b>, <b>--band</b> <i>INTEGER</i></dt> 
<dd>Size of the DP-band used in extension (-3 means log2 of query length; -2 means sqrt of query length; -1 means full dp; n means band of size 2n+1) In range [-3..1000]. Default: <i>-3</i>.</dd> 
<dt><b>-m</b>, <b>--extension-mode</b> <i>STRING</i></dt> 
<dd>Choice of extension algorithms. One of <i>auto</i>, <i>xdrop</i>, and <i>fullSerial</i>. Default: <i>auto</i>.</dd>
</dl> <h2>TUNING</h2>
<p>Tuning the seeding parameters and (de)activating alphabet reduction has a strong influence on both speed and sensitivity. We recommend the following alternative profiles for protein searches:</p>
<p>fast (high similarity): --seed-delta-increases-length on</p>
<p>sensitive (lower similarity): --seed-offset 3</p>
<p>For further information see the wiki: &lt;https://github.com/seqan/lambda/wiki&gt;</p> <h2>LEGAL</h2>
<p><b>lambda2 searchp Copyright:</b> 2013-2019 Hannes Hauswedell, released under the GNU AGPL v3 (or later); 2016-2019 Knut Reinert and Freie Universität Berlin, released under the 3-clause-BSDL <br/> <b>SeqAn Copyright:</b> 2006-2026 Knut Reinert, FU-Berlin; released under the 3-clause BSDL. <br/> <b>In your academic works please cite:</b> Hauswedell et al (2014); doi: 10.1093/bioinformatics/btu439 <br/> For full copyright and/or warranty information see <b>--copyright</b>.</p>
