---
title: "lastz_D(1)"
name: "lastz_d"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lastz_d/"
description: "lastz – pairwise aligning DNA sequences"
---

<p>lastz – pairwise aligning DNA sequences</p>
<p>lastz_D - pairwise aligning DNA sequences with double-float scoring</p> <h2>DESCRIPTION</h2>
<p>LASTZ is a drop-in replacement for BLASTZ, and is backward compatible with BLASTZ’s command-line syntax. That is, it supports all of BLASTZ’s options but also has additional ones, and may produce slightly different alignment results.</p> <h2>OPTIONS</h2>
<dl> 
<dt>target[[start..end]]</dt> 
<dd>spec/file containing target sequence (fasta, fastq, nib, 2bit or hsx); [start..end] defines a subrange of the file (use <b>--help</b>=<i>files</i> for more details)</dd> 
<dt>query[[start..end]]</dt> 
<dd>spec/file containing query sequences; if absent, queries come from stdin (if needed)</dd> 
<dt><b>--self</b></dt> 
<dd>the target sequence is also the query (this replaces the query file)</dd> 
<dt><b>--seed</b>=<i>match</i>&lt;length&gt;</dt> 
<dd>use a word with no gaps instead of a seed pattern</dd> 
<dt><b>--[no]transition</b>[=<i>2</i>]</dt> 
<dd>allow one or two transitions in a seed hit (by default a transition is allowed)</dd> 
<dt><b>--step=</b>&lt;length&gt;</dt> 
<dd>set step length (default is 1)</dd> 
<dt><b>--strand</b>=<i>both</i></dt> 
<dd>search both strands</dd> 
<dt><b>--strand</b>=<i>plus</i></dt> 
<dd>search + strand only (matching strand of query spec)</dd> 
<dt><b>--strand</b>=<i>minus</i></dt> 
<dd>search - strand only (opposite strand of query spec) (by default both strands are searched)</dd> 
<dt><b>--ambiguous</b>=<i>n[</i>,&lt;penalty&gt;] treat N as an ambiguous nucleotide</dt> 
<dd>(by default N is treated as a sequence splicing</dd>
<dd>character)</dd></dl>
<dl> 
<dt><b>--ambiguous</b>=<i>iupac[</i>,&lt;penalty&gt;] treat any ambiguous IUPAC-IUB character as a</dt> 
<dd>completely ambiguous nucleotide (by default any sequence file with B,D,H,K,M,R,S,V,W,Y</dd>
<dd>is rejected)</dd></dl>
<dl> 
<dt><b>--[no]gfextend</b></dt> 
<dd>perform gap-free extension of seed hits to HSPs (by default extension is performed)</dd> 
<dt><b>--[no]chain</b></dt> 
<dd>perform chaining</dd> 
<dt><b>--chain=</b>&lt;diag,anti&gt;</dt> 
<dd>perform chaining with given penalties for diagonal and anti-diagonal (by default no chaining is performed)</dd> 
<dt><b>--[no]gapped</b></dt> 
<dd>perform gapped alignment (instead of gap-free) (by default gapped alignment is performed)</dd> 
<dt><b>--notrivial</b></dt> 
<dd>do not output a trivial self-alignment block if the target and query happen to be identical</dd> 
<dt><b>--scores=</b>&lt;file&gt;</dt> 
<dd>read substitution scores from a file (default is HOXD70)</dd> 
<dt><b>--match=</b>&lt;R&gt;,&lt;P&gt;</dt> 
<dd>scores are +R/-P for match/mismatch</dd> 
<dt><b>--gap=</b>&lt;open,extend&gt;</dt> 
<dd>set gap open and extend penalties (default is 400,30)</dd> 
<dt><b>--xdrop=</b>&lt;score&gt;</dt> 
<dd>set x-drop threshold (default is 10*sub[A][A])</dd> 
<dt><b>--ydrop=</b>&lt;score&gt;</dt> 
<dd>set y-drop threshold (default is open+300extend)</dd> 
<dt><b>--noxtrim</b></dt> 
<dd>if x-drop extension encounters end of sequence, don't trim back to peak score (use this for short reads)</dd> 
<dt><b>--noytrim</b></dt> 
<dd>if y-drop extension encounters end of sequence, don't trim back to peak score (use this for short reads)</dd> 
<dt><b>--hspthresh=</b>&lt;score&gt;</dt> 
<dd>set threshold for high scoring pairs (default is 3000) ungapped extensions scoring lower are discarded &lt;score&gt; can also be a percentage or base count</dd> 
<dt><b>--exact=</b>&lt;length&gt;</dt> 
<dd>set threshold for exact matches if specified, exact matches are found rather than high scoring pairs (replaces <b>--hspthresh</b>)</dd> 
<dt><b>--inner=</b>&lt;score&gt;</dt> 
<dd>set threshold for HSPs during interpolation (default is no interpolation)</dd> 
<dt><b>--gappedthresh=</b>&lt;score&gt; set threshold for gapped alignments</dt> 
<dd>gapped extensions scoring lower are discarded &lt;score&gt; can also be a percentage or base count (default is to use same value as <b>--hspthresh</b>)</dd> 
<dt><b>--[no]entropy</b></dt> 
<dd>involve entropy in filtering high scoring pairs (default is &quot;entropy&quot;)</dd> 
<dt><b>--nomirror</b></dt> 
<dd>don't report mirror-image alignments when using <b>--self</b> (default is to skip processing them, but recreate them in the output)</dd> 
<dt><b>--allocate</b>:traceback=&lt;bytes&gt;</dt> 
<dd>space for trace-back information (default is 80.0M)</dd> 
<dt><b>--masking=</b>&lt;count&gt;</dt> 
<dd>mask any position in target hit this many times zero indicates no masking (default is no masking)</dd> 
<dt><b>--identity=</b>&lt;min&gt;[..&lt;max&gt;] filter alignments by percent identity</dt> 
<dd>0&lt;=min&lt;=max&lt;=100; blocks (or HSPs) outside min..max are discarded (default is no identity filtering)</dd> 
<dt><b>--coverage=</b>&lt;min&gt;[..&lt;max&gt;] filter alignments by percentage of query covered</dt> 
<dd>0&lt;=min&lt;=max&lt;=100; blocks (or HSPs) outside min..max are discarded (default is no query coverage filtering)</dd> 
<dt><b>--output=</b>&lt;file&gt;</dt> 
<dd>specify output alignment file; otherwise alignments are written to stdout</dd> 
<dt><b>--format=</b>&lt;type&gt;</dt> 
<dd>specify output format; one of lav, axt, maf, cigar, rdotplot, text or general (use <b>--help</b>=<i>formats</i> for more details) (by default output is LAV)</dd> 
<dt><b>--rdotplot=</b>&lt;file&gt;</dt> 
<dd>create an output file suitable for plotting in R.</dd> 
<dt><b>--progress=</b>&lt;n&gt;</dt> 
<dd>report processing of every nth query</dd> 
<dt><b>--version</b></dt> 
<dd>report the program version and quit</dd> 
<dt><b>--help</b></dt> 
<dd>list all options</dd> 
<dt><b>--help</b>=<i>files</i></dt> 
<dd>list information about file specifiers</dd> 
<dt><b>--help</b>=<i>formats</i></dt> 
<dd>list information about output file formats</dd> 
<dt><b>--help</b>=<i>shortcuts</i></dt> 
<dd>list blastz-compatible shortcuts</dd> 
<dt><b>--help</b>=<i>defaults</i></dt> 
<dd>list scoring defaults for your current settings</dd> 
<dt><b>--help</b>=<i>yasra</i></dt> 
<dd>list yasra-specific shortcuts</dd>
</dl> <h2>SEE ALSO</h2>
<p>The preceding list is not comprehensive. The most up-to-date list is available at http://www.bx.psu.edu/~rsharris/lastz</p> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
