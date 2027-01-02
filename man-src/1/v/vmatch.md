---
title: "vmatch(1)"
name: "vmatch"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vmatch/"
description: "vmatch – solve matching tasks"
---

<p>vmatch – solve matching tasks</p> <h2>SYNOPSIS</h2>
<pre><code>vmatch [options] indexname</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>vmatch</b> allows one to solve a multitude of different matching tasks over an index constructed by <b>mkvtree</b>. Each matching task is solved by a combination of options specifying</p>

<p>•the input,</p>

<p>•the kind of matches sought,</p>

<p>•additional constraints on the matches,</p>

<p>•the direction of the matches (in case of DNA),</p>

<p>•the kind of postprocessing to be done,</p>

<p>•the output mode and output format.</p>
<p>Additionally, if there is more than one algorithm to solve a certain matching task, <b>vmatch</b> allows one to specify which algorithm is to be used. <b>vmatch</b> supports computing the following kinds of matches:</p>

<p>1.match all substrings of the database sequences against itself. The matches can be one of the following kinds:</p>
<p>1.branching tandem repeats, i.e. repeats where the two instances of the repeat occur at consecutive positions</p>

<p>2.maximal repeats, i.e. pairs of maximal substrings occurring more than once in the database sequences</p>

<p>3.supermaximal repeats, i.e. pairs of maximal substrings occurring more than once in the database sequences, but not in any other maximal repeat</p> 
<p>2.match a set of query sequences (given in an extra query file) against the index. The matches can be one of the following kinds:</p>
<p>1.maximal substring matches, i.e. the substrings of the query sequences matching substrings of the database sequences. All matches exceeding some minimum length,extended maximally to the left and to the right, are reported.</p>

<p>2.maximal unique matches, i.e. the substrings of the query sequences matching substrings of the database sequences. A match is reported if it is unique in the database sequences as well as in the query sequences.</p>

<p>3.complete matches, i.e. a query sequence must completely match (i.e. from the first character to the last character) a substring of the database sequences.</p> <p>For all these match kinds, the matches themselves can be direct or palindromic (i.e. on the reverse strand, in case of DNA sequences). If required, DNA sequences are translated into six reading frames and the matches are computed on the protein level, and reported on the DNA level. Besides exact matches, also degenerate matches with a maximal number of errors (insertions, deletions, and mismatches) are supported. Moreover, degenerate matches can be derived from exact matches by extending these using a greedy extension strategy. This does not apply to complete matches. For all different match kinds, the matches delivered by <b>vmatch</b> can be selected according to their E-value, their identity value, or their match score.</p>
<p>In the default case, a match is reported as a formatted row of numbers, containing its lengths, the positions where it occurs, the E-value, the number of errors it contains, the match score, and the identity value. Optionally, an alignment of the sequences that are involved in the match can be reported. An important feature of <b>vmatch</b> is the capability of directly postprocessing the matches found in the following ways:</p>

<p>1.inverse output, i.e. report substrings of the database sequences or the query sequences not covered by a match</p>

<p>2.masking substrings of the database sequences or the query sequences covered by a match</p>

<p>3.clustering of a set of database sequences according to the matches found between these sequences. The output of this option can be a representation of the clusters, or a set of sequences each being representative for a cluster.</p>

<p>4.chaining of a set of matches, i.e. finding optimal subsets of all matches which do not cross</p>

<p>5.clustering of matches according to the pairwise similarities on the sequences involved inthe match</p>

<p>6.clustering of matches according to the positions where they occur</p>
<p>Finally, to accommodate many more kinds of user defined post processing tasks, <b>vmatch</b> provides the concept of selection functions. These provide an open interface which allow arbitrary on-the-fly postprocessing of the matches without output and parsing of the matches. For more details on this concept, see the manual.</p> <h2>OPTIONS</h2>
<p><b>-q</b> &lt;file&gt;</p>
<p>Specify files containing queries to be matched.</p>
<p><b>-dnavsprot</b> &lt;table&gt;</p>
<p>Perform six frame translation. Specify codon translation table by a number in the range [1,23] except for 7, 8, 17, 18, 19 and 20; (default is 1): 1 Standard 2 Vertebrate Mitochondrial 3 Yeast Mitochondrial 4 Mold Mitochondrial; Protozoan Mitochondrial; Coelenterate Mitochondrial; Mycoplasma; Spiroplasma 5 Invertebrate Mitochondrial 6 Ciliate Nuclear; Dasycladacean Nuclear; Hexamita Nuclear 9 Echinoderm Mitochondrial 10 Euplotid Nuclear 11 Bacterial 12 Alternative Yeast Nuclear 13 Ascidian Mitochondrial 14 Flatworm Mitochondrial 15 Blepharisma Macronuclear 16 Chlorophycean Mitochondrial 21 Trematode Mitochondrial 22 Scenedesmus Obliquus Mitochondrial 23 Thraustochytrium Mitochondrial</p>
<p><b>-tandem</b></p>
<p>Compute right branching tandem repeats.</p>
<p><b>-supermax</b></p>
<p>Compute supermaximal matches.</p>
<p><b>-mum</b></p>
<p>Compute maximal unique matches.</p>
<p><b>-complete</b></p>
<p>Specify that query sequences must match completely.</p>
<p><b>-dbnomatch</b> &lt;arg&gt;</p>
<p>Mask all database substrings containing a match; optional argument:</p>
<p>•keepleft means to not mask the left instance of a match</p>

<p>•keepright means to not mask the right instance of a match</p>

<p>•keepleftifsamesequence means to not mask the left instance of the match if the right instance occurs in the same sequence</p>

<p>•keeprightifsamesequence means to not mask the right instance of the match if the left instance occurs in the same sequence</p> <p><b>-qnomatch</b></p>
<p>Show all query substrings not containing a match.</p>
<p><b>-dbmaskmatch</b> &lt;arg&gt;</p>
<p>Mask all database substrings containing a match; optional argument:</p>
<p>•keepleft means to not mask the left instance of a match</p>

<p>•keepright means to not mask the right instance of a match</p>

<p>•keepleftifsamesequence means to not mask the left instance of the match if the right instance occurs in the same sequence</p>

<p>•keeprightifsamesequence means to not mask the right instance of the match if the left instance occurs in the same sequence</p> <p><b>-qmaskmatch</b></p>
<p>Mask all query substrings containing a match.</p>
<p><b>-pp</b></p>
<p>Generic postprocessing of matches.</p>
<p><b>-online</b></p>
<p>Run algorithms online without using the index.</p>
<p><b>-qspeedup</b> &lt;level&gt;</p>
<p>Specify speedup level when matching queries (0: fast, 2: faster; default is 2), beware of time/space tradeoff.</p>
<p><b>-d</b></p>
<p>Compute direct matches (default).</p>
<p><b>-p</b></p>
<p>Compute palindromic (i.e. reverse complemented matches).</p>
<p><b>-h</b> &lt;dist&gt;</p>
<p>Specify the allowed hamming distance &gt; 0. In combination with option <b>-complete</b> one can switch on the percentage search mode or the best search mode for the percentage search mode use an argument of the form ip (where i is a positive integer). This means that up to i*100/m mismatches are allowed in a match of a query of length m. For the best search mode use an argument of the form ib where i is a positive integer. This means that in a first phase the minimum threshold q is determined such that there is still a match with q mismatches. q is in the range 0 to i*100/m.</p>
<p><b>-e</b> &lt;dist&gt;</p>
<p>Specify the allowed edit distance &gt; 0. In combination with option <b>-complete</b> one can switch on the percentage search mode or the best search mode for the percentage search mode use an argument of the form ip (where i is a positive integer). This means that up to i*100/m differences are allowed in a match of a query of length m. For the best search mode use an argument of the form ib where i is a positive integer. This means that in a first phase the minimum threshold q is determined such that there is still a match with q differences. q is in the range 0 to i*100/m.</p>
<p><b>-allmax</b></p>
<p>Show all maximal matches in the order of their computation.</p>
<p><b>-seedlength</b> &lt;length&gt;</p>
<p>Specify the seed length.</p>
<p><b>-hxdrop</b> &lt;value&gt;</p>
<p>Specify the xdrop value for hamming distance extension.</p>
<p><b>-exdrop</b> &lt;value&gt;</p>
<p>Specify the xdrop value for edit distance extension.</p>
<p><b>-i</b></p>
<p>Give information about number of different matches.</p>
<p><b>-dbcluster</b> &lt;args&gt;</p>
<p>Cluster the database sequences.</p>
<p>•first argument is percentage of shorter string to be included in match,</p>

<p>•second argument is percentage of larger string to be included in match,</p>

<p>•third optional argument is filenameprefix,</p>

<p>•fourth optional argument is (minclustersize, maxclustersize)</p> <p><b>-nonredundant</b></p>
<p>Generate file with non-redundant set of sequences; only works together with option <b>-dbcluster</b>.</p>
<p><b>-selfun</b> &lt;file&gt;</p>
<p>Specify shared object file containing selection function.</p>
<p><b>-l</b> &lt;length&gt;</p>
<p>Specify that match must have the given length, optionally specify minimum and maximum size of gaps between repeat instances.</p>
<p><b>-leastscore</b> &lt;score&gt;</p>
<p>Specify the minimum score of a match.</p>
<p><b>-evalue</b> &lt;value&gt;</p>
<p>Specify the maximum E-value of a match.</p>
<p><b>-identity</b> &lt;value&gt;</p>
<p>Specify minimum identity of match in range [1..100%].</p>
<p><b>-sort</b> &lt;mode&gt;</p>
<p>Sort the matches, additional argument is mode: la: ascending order of length ld: descending order of length ia: ascending order of first position id: descending order of first position ja: ascending order of second position jd: descending order of second position ea: ascending order of Evalue ed: descending order of Evalue sa: ascending order of score sd: descending order of score ida: ascending order of identity idd: descending order of identity</p>
<p><b>-best</b> &lt;n&gt;</p>
<p>Show the best matches (those with smallest E-values), default is best 50.</p>
<p><b>-s</b></p>
<p>Show the alignment of matching sequences.</p>
<p><b>-showdesc</b></p>
<p>Show sequence description of match.</p>
<p><b>-f</b></p>
<p>Show filename where match occurs.</p>
<p><b>-absolute</b></p>
<p>Show absolute positions.</p>
<p><b>-nodist</b></p>
<p>Do not show distance of match.</p>
<p><b>-noevalue</b></p>
<p>Do not show E-value of match.</p>
<p><b>-noscore</b></p>
<p>Do not show score of match.</p>
<p><b>-noidentity</b></p>
<p>Do not show identity of match.</p>
<p><b>-v</b></p>
<p>Verbose mode.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package.</p>
<p><b>-help</b></p>
<p>Show basic options.</p>
<p><b>-help+</b></p>
<p>Show all options.</p> <h2>SEE ALSO</h2>
<p>vmatchselect(1)</p>
