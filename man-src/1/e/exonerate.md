---

title: "exonerate(1)"
name: "exonerate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exonerate/"
description: "exonerate – a generic tool for sequence comparison"
---

<p>exonerate – a generic tool for sequence comparison</p>
 <h2>SYNOPSIS</h2>
<pre><code>exonerate [ options ] &lt;query path&gt; &lt;target path&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>exonerate</b> is a general tool for sequence comparison.</p>
<p>It uses the <b>C4</b> dynamic programming library. It is designed to be both general and fast. It can produce either gapped or ungapped alignments, according to a variety of different alignment models. The C4 library allows sequence alignment using a reduced space full dynamic programming implementation, but also allows automated generation of heuristics from the alignment models, using bounded sparse dynamic programming, so that these alignments may also be rapidly generated. Alignments generated using these heuristics will represent a valid path through the alignment model, yet (unlike the exhaustive alignments), the results are not guaranteed to be optimal.</p>
 <h2>CONVENTIONS</h2>
<p>A number of conventions (and idiosyncracies) are used within exonerate. An understanding of them facilitates interpretation of the output.</p>
<dl> 
<dt><b>Coordinates</b></dt> 
<dd>An in-between coordinate system is used, where the positions are counted between the symbols, rather than on the symbols. This numbering scheme starts from zero. This numbering is shown below for the sequence &quot;ACGT&quot;:  <pre> A C G T
0 1 2 3 4

    </pre> Hence the subsequence &quot;CG&quot; would have start=1, end=3, and length=2. This coordinate system is used internally in exonerate, and for all the output formats produced with the exception of the &quot;human readable&quot; alignment display and the GFF output where convention and standards dictate otherwise.</dd> 
<dt><b>Reverse Complements</b></dt> 
<dd>When an alignment is reported on the reverse complement of a sequence, the coordinates are simply given on the reverse complement copy of the sequence. Hence positions on the sequences are never negative. Generally, the forward strand is indicated by '+', the reverse strand by '-', and an unknown or not-applicable strand (as in the case of a protein sequence) is indicated by '.'</dd> 
<dt><b>Alignment Scores</b></dt> 
<dd>Currently, only the raw alignment scores are displayed. This score just is the sum of transistion scores used in the dynamic programming. For example, in the case of a Smith-Waterman alignment, this will be the sum of the substitution matrix scores and the gap penalties.  </dd>
</dl> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt>Most arguments have short and long forms. The long forms</dt> 
<dd>are more likely to be stable over time, and hence should be used in scripts which call exonerate.</dd> 
<dt><b>-h | --shorthelp &lt;boolean&gt;</b></dt> 
<dd>Show help. This will display a concise summary of the available options, defaults and values currently set.</dd> 
<dt><b>--help &lt;boolean&gt;</b></dt> 
<dd>This shows all the help options including the defaults, the value currently set, and the environment variable which may be used to set each parameter. There will be an indication of which options are mandatory. Mandatory options have no default, and must have a value supplied for exonerate to run. If mandatory options are used in order, their flags may be skipped from the command line (see examples below). Unlike this man page, the information from this option will always be up to date with the latest version of the program.</dd> 
<dt><b>-v | --version &lt;boolean&gt;</b></dt> 
<dd>Display the version number. Also displays other information such as the build date and glib version used.  </dd>
</dl> <h2>SEQUENCE INPUT OPTIONS</h2>
<p>Pairwise comparisons will be performed between all query sequences and all target sequences. Generally, for the best performance, shorter sequences (eg. ESTs, shotgun reads, proteins) should be used as the query sequences, and longer sequences (eg. genomic sequences) should be used as the target sequences.</p>
<dl> 
<dt><b>-q | --query &lt;paths&gt;</b></dt> 
<dd>Specify the query sequences required. These must be in a FASTA format file. Single or muiltiple query sequences may be supplied. Additionally multiple copies of the fasta file may be supplied following a --query flag, or by using with multiple --query flags.</dd> 
<dt><b>-t | --target &lt;paths&gt;</b></dt> 
<dd>Specify the target sequences required. Also, must be in a FASTA format file. As with the query sequences, single or multiple target sequences and files may be supplied. The target filename may by replace by a server name and port number in the form of <b>hostname:port</b> when using <b>exonerate-server.</b> See the man page for <b>exonerate-server</b> for more information on running exonerate in client:server mode. <b>NEW(v2.4.0):</b> multiple servers may now be used. These will be queried in parallel if you have set the <b>--cores</b> option. <b>NEW(v2.4.0):</b> If an input file is not a FASTA format file, it is assumed to contain a list of other fasta files, directories or servers (one per line).</dd> 
<dt><b>-Q | --querytype &lt;dna | protein&gt;</b></dt> 
<dd>Specify the query type to use. If this is not supplied, the query type is assumed to be DNA when the first sequence in the file contains more than 85% [ACGTN] bases. Otherwise, it is assumed to be peptide. This option forces the query type as some nucleotide and peptide sequences can fall either side of this threshold.</dd> 
<dt><b>-T | --targettype &lt;dna | protein&gt;</b></dt> 
<dd>Specify the target type to use. The same as <b>--querytype</b> (above), except that it applies to the target. Specifying the sequence type will avoid the overhead of having to read the first sequence in the database twice (which may be significant with chromosome-sized sequences)</dd> 
<dt><b>--querychunkid &lt;id&gt;</b></dt> 
 
<dt><b>--querychunktotal &lt;total&gt;</b></dt> 
 
<dt><b>--targetchunkid &lt;id&gt;</b></dt> 
 
<dt><b>--targetchunktotal &lt;total&gt;</b></dt> 
<dd>These options to facilitate running exonerate on compute farms, and avoid having to split up sequence databases into small chunks to run on different nodes. If, for example, you wished to split the target database into three parts, you would run three exonerate jobs on different nodes including the options:</dd>
</dl>
 <dl> 
<dt>--targetchunkid 1 --targetchunktotal 3</dt> 
 
<dt>--targetchunkid 2 --targetchunktotal 3</dt> 
 
<dt>--targetchunkid 3 --targetchunktotal 3</dt> 

</dl>
<p>NB. The granularity offered by this option only goes down to a single sequence, so when there are more chunks than sequences in the database, some processes will do nothing.</p> 
<dl> 
<dt><b>-V | --verbose &lt;int&gt;</b></dt> 
<dd>Be verbose - show information about what is going on during the analysis. The default is 1 (little information), the higher the number given, the more information is printed. To silence all the default output from exonerate, use --verbose 0 --showalignment no --showvulgar no  </dd>
</dl> <h2>ANALYSIS OPTIONS</h2>
<dl> 
<dt><b>-E | --exhaustive &lt;boolean&gt;</b></dt> 
<dd>Specify whether or not exhaustive alignment should be used. By default, this is FALSE, and alignment heuristics will be used. If it is set to TRUE, an exhaustive alignment will be calculated. This requires quadratic time, and will be much, much slower, but will provide the optimal result for the given model.</dd> 
<dt><b>-B | --bigseq &lt;int&gt;</b></dt> 
<dd>Perform alignment of large (multi-megabase) sequences. This is very memory efficient and fast when both sequences are chromosome-sized, but currently does not currently permit the use of a word neighbourhood (ie. exactly matching seeds only).</dd> 
<dt><b>--revcomp &lt;boolean&gt;</b></dt> 
<dd>Include comparison of the reverse complement of the query and target where possible. By default, this option is enabled, but when you know the gene is definitely on the forward strand of the query and target, this option can halve the time taken to compute alignments.</dd> 
<dt><b>--forcescan &lt;none | query | target&gt;</b></dt> 
<dd>Force the FSM to scan the query sequence rather than the target. This option is useful, for example, if you have a single piece of genomic sequence and you with to compare it to the whole of dbEST. By scanning the database, rather than the query, the analysis will be completed much more quickly, as the overheads of multiple query FSM construction, multiple target reading and splice site predictions will be removed. By default, exonerate will guess the optimal strategy based on database sequence sizes.</dd> 
<dt><b>--saturatethreshold &lt;number&gt;</b></dt> 
<dd>When set to zero, this option does nothing. Otherwise, once more than this number of words (in addition to the expected number of words by chance) have matched a position on the query, the position on the query will be 'numbed' (ignore further matches) for the current pairwise comparison.</dd> 
<dt><b>--customserver &lt;command&gt;</b></dt> 
<dd>When using exonerate in client:server mode with a non-standard server, this command allows you to send a custom command to the server. This command is sent by the client (exonerate) before any other commands, and is provided as a way of passing parameters or other commands specific to the custom server. See the <b>exonerate-server</b> man page for more information on running exonerate in client:server mode.</dd> 
<dt><b>--cores &lt;number&gt;</b></dt> 
<dd>The number of cores/CPUs/threads that should be used. On a multi-core or multi-CPU machine, increasing this ammount allows alignment computations to run in parallel on separate CPUs/cores. NB. Generally, it is better to parallelise the analysis by splitting it up into separate jobs, but this option may prove useful for problems such as interactive single-gene queries.  </dd>
</dl> <h2>FASTA DATABASE OPTIONS</h2>
<dl> 
<dt><b>--fastasuffix &lt;extension&gt;</b></dt> 
<dd>If any of the inputs given with <b>--query</b> or <b>--target</b> are directories, then exonerate will recursively descent these directories, reading all files ending with this suffix as fasta format input.  </dd>
</dl> <h2>GAPPED ALIGNMENT OPTIONS</h2>
<dl> 
<dt><b>-m | --model &lt;alignment model&gt;</b></dt> 
<dd>Specify the alignment model to use. The models currently supported are:</dd>
</dl>
 <dl> 
<dt><b>ungapped</b></dt> 
<dd>The simplest type of model, used by default. An appropriate model with be selected automatically for the type of input sequences provided.</dd> 
<dt><b>ungapped:trans</b></dt> 
<dd>This ungapped model includes translation of all frames of both the query and target sequences. This is similar to an ungapped tblastx type search.</dd> 
<dt><b>affine:global</b></dt> 
<dd>This performs gapped global alignment, similar to the Needleman-Wunsch algorithm, except with affine gaps. Global alignment requires that both the sequences in their entirety are included in the alignment.</dd> 
<dt><b>affine:bestfit</b></dt> 
<dd>This performs a best fit or best location alignment of the query onto the target sequence. The entire query sequence will be included in the alignment, but only the best location for its alignment on the target sequence.</dd> 
<dt><b>affine:local</b></dt> 
<dd>This is local alignment with affine gaps, similar to the Smith-Waterman-Gotoh algorithm. A general-purpose alignment algorithm. As this is local alignment, any subsequence of the query and target sequence may appear in the alignment.</dd> 
<dt><b>affine:overlap</b></dt> 
<dd>This type of alignment finds the best overlap between the query and target. The overlap alignment must include the start of the query or target and the end of the query or the target sequence, to align sequences which overlap at the ends, or in the mid-section of a longer sequence.. This is the type of alignment frequently used in assembly algorithms.</dd> 
<dt><b>est2genome</b></dt> 
<dd>This model is similar to the affine:local model, but it also includes intron modelling on the target sequence to allow alignment of spliced to unspliced coding sequences for both forward and reversed genes. This is similar to the alignment models used in programs such as EST_GENOME and sim4.</dd> 
<dt><b>ner</b></dt> 
<dd>NERs are non-equivalenced regions - large regions in both the query and target which are not aligned. This model can be used for protein alignments where strongly conserved helix regions will be aligned, but weakly conserved loop regions are not. Similarly, this model could be used to look for co-linearly conserved regions in comparison of genomic sequences.</dd> 
<dt><b>protein2dna</b></dt> 
<dd>This model compares a protein sequence to a DNA sequence, incorporating all the appropriate gaps and frameshifts.</dd> 
<dt><b>protein2dna:bestfit</b></dt> 
<dd>This is a bestfit version of the protein2dna model, with which the entire protein is included in the alignment. It is currently only available when using exhaustive alignment.</dd> 
<dt><b>protein2genome</b></dt> 
<dd>This model allows alignment of a protein sequence to genomic DNA. This is similar to the protein2dna model, with the addition of modelling of introns and intron phases. This model is similar to those used by genewise.</dd> 
<dt><b>protein2genome:bestfit</b></dt> 
<dd>This is a bestfit version of the protein2genome model, with which the entire protein is included in the alignment. It is currently only available when using exhaustive alignment.</dd> 
<dt><b>coding2coding</b></dt> 
<dd>This model is similar to the ungapped:trans model, except that gaps and frameshifts are allowed. It is similar to a gapped tblastx search.</dd> 
<dt><b>coding2genome</b></dt> 
<dd>This is similar to the est2genome model, except that the query sequence is translated during comparison, allowing a more sensitive comparison.</dd> 
<dt><b>cdna2genome</b></dt> 
<dd>This combines properties of the est2genome and coding2genome models, to allow modeling of an whole cDNA where a central coding region can be flanked by non-coding UTRs. When the CDS start and end is known it may be specified using the --annotation option (see below) to permit only the correct coding region to appear in the alignemnt.</dd> 
<dt><b>genome2genome</b></dt> 
<dd>This model is similar to the coding2coding model, except introns are modelled on both sequences. (not working well yet)  </dd>
</dl> <dl> 
<dt>The short names u, u:t, a:g, a:b, a:l, a:o, e2g, ner,</dt> 
<dd>p2d, p2d:b p2g, p2g:b, c2c, c2g cd2g and g2g can also be used for specifying models.</dd> 
<dt><b>-s | --score &lt;threshold&gt;</b></dt> 
<dd>This is the overall score threshold. Alignments will not be reported below this threshold. For heuristic alignments, the higher this threshold, the less time the analysis will take.</dd> 
<dt><b>--percent &lt;percentage&gt;</b></dt> 
<dd>Report only alignments scoring at least this percentage of the maximal score for each query. eg. use <b>--percent 90</b> to report alignments with 90% of the maximal score optainable for that query. This option is useful not only because it reduces the spurious matches in the output, but because it generates query-specific thresholds (unlike <b>--score</b> ) for a set of queries of differing lengths, and will also speed up the search considerably. <b>NB.</b> with this option, it is possible to have a cDNA match its corresponding gene exactly, yet still score less than 100%, due to the addition of the intron penalty scores, hence this option must be used with caution.</dd> 
<dt><b>--showalignment &lt;boolean&gt;</b></dt> 
<dd>Show the alignments in an human readable form.</dd> 
<dt><b>--showsugar &lt;boolean&gt;</b></dt> 
<dd>Display &quot;sugar&quot; output for ungapped alignments. Sugar is Simple UnGapped Alignment Report, which displays ungapped alignments one-per-line. The sugar line starts with the string &quot;sugar:&quot; for easy extraction from the output, and is followed by the the following 9 fields in the order below:</dd>
</dl>
 <dl> 
<dt><b>query_id</b></dt> 
<dd>Query identifier</dd> 
<dt><b>query_start</b></dt> 
<dd>Query position at alignment start</dd> 
<dt><b>query_end</b></dt> 
<dd>Query position alignment end</dd> 
<dt><b>query_strand</b></dt> 
<dd>Strand of query matched</dd> 
<dt><b>target_id</b></dt> 
<dd>|</dd> 
<dt><b>target_start</b></dt> 
<dd>| the same 4 fields</dd> 
<dt><b>target_end</b></dt> 
<dd>| for the target sequence</dd> 
<dt><b>target_strand</b></dt> 
<dd>|</dd> 
<dt><b>score</b></dt> 
<dd>The raw alignment score</dd>
</dl> <dl> 
<dt><b>--showcigar &lt;boolean&gt;</b></dt> 
<dd>Show the alignments in &quot;cigar&quot; format. Cigar is a Compact Idiosyncratic Gapped Alignment Report, which displays gapped alignments one-per-line. The format starts with the same 9 fields as sugar output (see above), and is followed by a series of &lt;operation, length&gt; pairs where operation is one of match, insert or delete, and the length describes the number of times this operation is repeated.</dd> 
<dt><b>--showvulgar &lt;boolean&gt;</b></dt> 
<dd>Shows the alignments in &quot;vulgar&quot; format. Vulgar is Verbose Useful Labelled Gapped Alignment Report, This format also starts with the same 9 fields as sugar output (see above), and is followed by a series of &lt;label, query_length, target_length&gt; triplets. The label may be one of the following:</dd>
</dl>
 <dl> 
<dt><b>M</b></dt> 
<dd>Match</dd> 
<dt><b>C</b></dt> 
<dd>Codon</dd> 
<dt><b>G</b></dt> 
<dd>Gap</dd> 
<dt><b>N</b></dt> 
<dd>Non-equivalenced region</dd> 
<dt><b>5</b></dt> 
<dd>5' splice site</dd> 
<dt><b>3</b></dt> 
<dd>3' splice site</dd> 
<dt><b>I</b></dt> 
<dd>Intron</dd> 
<dt><b>S</b></dt> 
<dd>Split codon</dd> 
<dt><b>F</b></dt> 
<dd>Frameshift</dd>
</dl> <dl> 
<dt><b>--showquerygff &lt;boolean&gt;</b></dt> 
<dd>Report GFF output for features on the query sequence. See http://www.sanger.ac.uk/Software/formats/GFF for more information.</dd> 
<dt><b>--showtargetgff &lt;boolean&gt;</b></dt> 
<dd>Report GFF output for features on the target sequence.</dd> 
<dt><b>--ryo &lt;format&gt;</b></dt> 
<dd>Roll-your-own output format. This allows specification of a printf-esque format line which is used to specify which information to include in the output, and how it is to be shown. The format field may contain the following fields:</dd>
</dl>
 <dl> 
<dt><b>%[qt][idlsSt]</b></dt> 
<dd>For either {query,target}, report the {id,definition,length,sequence,Strand,type} Sequences are reported in a fasta-format like block (no headers).</dd> 
<dt><b>%[qt]a[bels]</b></dt> 
<dd>For either {query,target} region which occurs <b>in the alignment,</b> report the {begin,end,length,sequence}</dd> 
<dt><b>%[qt]c[bels]</b></dt> 
<dd>For either {query,target} region which occurs in the <b>coding sequence</b> in the alignment, report the {begin,end,length,sequence}</dd> 
<dt><b>%s</b></dt> 
<dd>The raw score</dd> 
<dt><b>%r</b></dt> 
<dd>The rank (in results from a bestn search)</dd> 
<dt><b>%m</b></dt> 
<dd>Model name</dd> 
<dt><b>%e[tism]</b></dt> 
<dd>Equivalenced {total,id,similarity,mismatches} (ie. %em == (%et - %ei))</dd> 
<dt><b>%p[isS]</b></dt> 
<dd>Percent {id,similarity,Self} over the equivalenced portions of the alignment. (ie. %pi == 100*(%ei / %et)). Percent Self is the score over the equivalenced portions of the alignment as a percentage of the self comparison score of the query sequence.</dd> 
<dt><b>%g</b></dt> 
<dd>Gene orientation ('+' = forward, '-' = reverse, '.' = unknown)</dd> 
<dt><b>%S</b></dt> 
<dd>Sugar block (the 9 fields used in sugar output (see above)</dd> 
<dt><b>%C</b></dt> 
<dd>Cigar block (the fields of a cigar line after the sugar portion)</dd> 
<dt><b>%V</b></dt> 
<dd>Vulgar block (the fields of a vulgar line after the sugar portion)</dd> 
<dt><b>%%</b></dt> 
<dd>Expands to a percentage sign (%)</dd> 
<dt><b>\n</b></dt> 
<dd>Newline</dd> 
<dt><b>\t</b></dt> 
<dd>Tab</dd> 
<dt><b>\\</b></dt> 
<dd>Expands to a backslash (\)</dd> 
<dt><b>\{</b></dt> 
<dd>Open curly brace</dd> 
<dt><b>\}</b></dt> 
<dd>Close curly brace</dd> 
<dt><b>{</b></dt> 
<dd>Begin per-transition output section</dd> 
<dt><b>}</b></dt> 
<dd>End per-transition output section</dd> 
<dt><b>%P[qt][sabe]</b></dt> 
<dd>Per-transition output for {query,target} {sequence,advance,begin,end}</dd> 
<dt><b>%P[nsl]</b></dt> 
<dd>Per-transition output for {name,score,label}</dd>
</dl> <p>This option is very useful and flexible. For example, to report all the sections of query sequences which feature in alignments in fasta format, use:</p>
<p>--ryo <b>&quot;&gt;%qi %qd\n%qas\n&quot;</b></p>
<p>To output all the symbols and scores in an alignment, try something like:</p>
<p>--ryo <b>&quot;%V{%Pqs %Pts %Ps\n}&quot;</b></p>
<dl> 
<dt><b>-n | --bestn &lt;number&gt;</b></dt> 
<dd>Report the best N results for each query. (Only results scoring better than the score threshold <br/> will be reported). The option reduces the amount of output generated, and also allows exonerate to speed up the search.</dd> 
<dt><b>-S | --subopt &lt;boolean&gt;</b></dt> 
<dd>This option allows for the reporting of (Waterman-Eggert style) suboptimal alignments. (It is on by default.) All suboptimal (ie. non-intersecting) alignments will be reported for each pair of sequences scoring at least the threshold provided by <b>--score.</b> <p>When this option is used with exhaustive alignments, several full quadratic time passes will be required, so the running time will be considerably increased.</p> </dd> 
<dt><b>-g | --gappedextension &lt;boolean&gt;</b></dt> 
<dd>Causes a gapped extension stage to be performed ie. dynamic programming is applied in arbitrarily shaped and dynamically sized regions surrounding HSP seeds. The extension threshold is controlled by the --extensionthreshold option. <p>Although sometimes slower than BSDP, gapped extension improves sensitivity with weak, gap-rich alignments such as during cross-species comparison.</p> <p><b>NB. This option is now the default. Set it to false</b> to reverse to the old BSDP type alignments. This option may be slower than BSDP for some large scale analyses with simple alignment models.</p> </dd> 
<dt><b>--refine &lt;strategy&gt;</b></dt> 
<dd>Force exonerate to refine alignments generated by heuristics using dynamic programming over larger regions. This takes more time, but improves the quality of the final alignments. <p>The strategies available for refinement are:</p> </dd>
</dl>
 <dl> 
<dt><b>none</b></dt> 
<dd>The default - no refinement is used.</dd> 
<dt><b>full</b></dt> 
<dd>An exhaustive alignment is calculated from the pair of sequences in their entirety.</dd> 
<dt><b>region</b></dt> 
<dd>DP is applied just to the region of the sequences covered by the heuristic alignment.</dd>
</dl> <dl> 
<dt><b>--refineboundary &lt;size&gt;</b></dt> 
<dd>Specify an extra boundary to be included in the region subject to alignment during refinement by region.</dd>
</dl>
 <h2>VITERBI ALGORITHM OPTIONS</h2>
<dl> 
<dt><b>-D | --dpmemory &lt;Mb&gt;</b></dt> 
<dd>The exhaustive alignment traceback routines use a Hughey-style reduced memory technique. This option specifies how much memory will be used for this. Generally, the more memory is permitted here, the faster the alignments will be produced.  </dd>
</dl> <h2>CODE GENERATION OPTIONS</h2>
<dl> 
<dt><b>-C | --compiled &lt;boolean&gt;</b></dt> 
<dd>This option allows disabling of generated code for dynamic programming. It is mainly used during development of exonerate. When set to FALSE, an &quot;interpreted&quot; version of the dynamic programming implementation is used, which is much slower.  </dd>
</dl> <h2>HEURISTIC OPTIONS</h2>
<p><b>--terminalrangeint</b></p>
<p><b>--terminalrangeext</b></p>
<p><b>--joinrangeint</b></p>
<p><b>--joinrangeext</b></p>
<p><b>--spanrangeint</b></p>
<dl> 
<dt><b>--spanrangeext</b></dt> 
<dd>These options are used to specify the size of the sub-alignment regions to which DP is applied around the ends of the HSPs. This can be at the HSP ends (terminal range), between HSPs (join range), or between HSPs which may be connected by a large region such as an intron or non-equivalenced region (span range). These ranges can be specified for a number of matches back onto the HSP (internal range) or out from the HSP (external range).  </dd>
</dl> <h2>SEEDED DYNAMIC PROGRAMMING OPTIONS</h2>
<dl> 
<dt><b>-x | --extensionthreshold &lt;score&gt;</b></dt> 
<dd>This is the amount by which the score will be allowed to degrade during SDP. This is the equivalent of the hspdropoff penalties, except it is applied during dynamic programming, not HSP extension. Decreasing this parameter will increase the speed of the SDP, and increasing it will increase the sensitivity.</dd> 
<dt><b>--singlepass &lt;boolean&gt;</b></dt> 
<dd>By default the suboptimal SDP alignments are reported by a singlepass algorithm, but may miss some suboptimal alignments that are close together. This option can be used to force the use of a multipass suboptimal alignment algorithm for SDP, resulting in higher quality suboptimal alignments.</dd>
</dl> <h2>BSDP OPTIONS</h2>
<dl> 
<dt><b>--joinfilter &lt;limit&gt;</b></dt> 
<dd>(experimental) <p>Only allow consider this number of SARs for joining HSPs together. The SARs with the highest potential for appearing in a high-scoring alignment are considered. This option useful for limiting time and memory usage when searching unmasked data with repetitive sequences, but should not be set too low, as valid matches may be ignored. Something like <b>--joinfilter 32</b> seems to work well.</p> </dd>
</dl> <h2>SEQUENCE OPTIONS</h2>
<dl> 
<dt><b>--annotation &lt;path&gt;</b></dt> 
<dd>Specify basic sequence annotation information. This is most useful with the cdna2genome model, but will work with other models. The annotation file contains four fields per line:</dd>
</dl>
 <dl> 
<dt>&lt;id&gt; &lt;strand&gt; &lt;cds_start&gt; &lt;cds_length&gt;</dt> 
 
<dt>Here is a simple example of such a file for 4 cDNAs:</dt> 
 
<dt>dhh.human.cdna + 308 1191</dt> 

</dl>
<p>dhh.mouse.cdna + 250 1191</p>
<p>csn7a.human.cdna + 178 828</p>
<p>csn7a.mouse.cdna + 126 828</p>
<p>These annotation lines will also work when only the first two fields are used. This can be used when specifying which strand of a specific sequence should be included in a comparison.</p>  <h2>SYMBOL COMPARISON OPTIONS</h2>
<dl> 
<dt><b>--softmaskquery &lt;boolean&gt;</b></dt> 
<dd>Indicate that the query is softmasked. See description below for <b>--softmasktarget</b></dd> 
<dt><b>--softmasktarget &lt;boolean&gt;</b></dt> 
<dd>Indicate that the target is softmasked. In a softmasked sequence file, instead of masking regions by Ns or Xs they are masked by putting those regions in lower case (and with unmasked regions in upper case). This option allows the masking to be ignored by some parts of the program, combining the speed of searching masked data with sensitivity of searching unmasked data. The utility <b>fastasoftmask</b> supplied which is supplied with exonerate can be used for producing softmasked sequence from conventionally masked sequence.</dd> 
<dt><b>-d | --dnasubmat &lt;name&gt;</b></dt> 
<dd>Specify the the substitution matrix to be used for DNA comparison. This should be a path to a substitution matrix in same format as that which is used by blast.</dd> 
<dt><b>-p | --proteinsubmat &lt;name&gt;</b></dt> 
<dd>Specify the the substitution matrix to be used for protein comparison. (Both DNA and protein substitution matrices are required for some types of analysis). The use of the special names, <b>nucleic, blosum62, pam250, edit</b> or <b>identity</b> will cause built-in substitution matrices to be used.</dd>
</dl> <h2>ALIGNMENT SEEDING OPTIONS</h2>
<dl> 
<dt><b>-M | --fsmmemory &lt;Mb&gt;</b></dt> 
<dd>Specify the amount of memory to use for the FSM in heuristic analyses. exonerate multiplexes the query to accelerate large-throughput database queries. This figure should always be less than the physical memory on the machine, but when searching large databases, generally, the more memory it is allowed to use, the faster it will go.</dd> 
<dt><b>--forcefsm &lt;none | normal | compact&gt;</b></dt> 
<dd>Force the use of more compact finite state machines for analyses involving big sequences and large word neighbourhoods. By default, exonerate will pick a sensible strategy, so this option will rarely need to be set.</dd> 
<dt><b>--wordjump &lt;int&gt;</b></dt> 
<dd>The jump between query words used to yield the word neighbourhood. If set to 1, every word is used, if set to 2, every other word is used, and if set to the wordlength, only non-overlapping words will be used. This option reduces the memory requirements when using very large query sequences, and makes the search run faster, but it also damages search sensitivity when high values are set.</dd> 
<dt><b>--wordambiguity &lt;limit&gt;</b></dt> 
<dd>This option may be used to allow alignment seeds containing IUPAC ambiguity symbols. The limit is the maximum number of ambiguous words allowed at a single position. If this limit is reached then the position is not used for alignment seeding. Using this option may slow down a search. For large datasets, it is recommended to use <b>esd2esi --wordambiguity</b> instead, as then the speed overhead is only incurred during indexing, rather than during the database searching itself. NB. This option only works for IUPAC symbols in the target sequence. Query words containing IUPAC symbols are (currently) excluded from seeding.</dd>
</dl> <h2>AFFINE MODEL OPTIONS</h2>
<dl> 
<dt><b>-o | --gapopen &lt;penalty&gt;</b></dt> 
<dd>This is the gap open penalty.</dd> 
<dt><b>-e | --gapextend &lt;penalty&gt;</b></dt> 
<dd>This is the gap extension penalty.</dd> 
<dt><b>--codongapopen &lt;penalty&gt;</b></dt> 
<dd>This is the codon gap open penalty.</dd> 
<dt><b>--codongapextend &lt;penalty&gt;</b></dt> 
<dd>This is the codon gap extension penalty.</dd>
</dl> <h2>NER OPTIONS</h2>
<dl> 
<dt><b>--minner &lt;boolean&gt;</b></dt> 
<dd>Minimum NER length allowed.</dd> 
<dt><b>--maxner &lt;length&gt;</b></dt> 
<dd>Maximum NER length allowed. NB. this option only affects heuristic alignments.</dd> 
<dt><b>--neropen &lt;penalty&gt;</b></dt> 
<dd>Penalty for opening a non-equivalenced region.</dd>
</dl> <h2>INTRON MODELLING OPTIONS</h2>
<dl> 
<dt><b>--minintron &lt;length&gt;</b></dt> 
<dd>Minimum intron length limit. NB. this option only affects heuristic alignments. This is not a hard limit - it only affects size of introns which are sought during heuristic alignment.</dd> 
<dt><b>--maxintron &lt;length&gt;</b></dt> 
<dd>Maximum intron length limit. See notes above for <b>--minintron</b></dd> 
<dt><b>-i | --intronpenalty &lt;penalty&gt;</b></dt> 
<dd>Penalty for introduction of an intron.</dd>
</dl> <h2>FRAMESHIFT MODELLING OPTIONS</h2>
<dl> 
<dt><b>-f | --frameshift &lt;penalty&gt;</b></dt> 
<dd>The penalty for the inclusion of a frameshift in an alignment.</dd>
</dl> <h2>ALPHABET OPTIONS</h2>
<dl> 
<dt><b>--useaatla &lt;boolean&gt;</b></dt> 
<dd>Use three-letter abbreviations for AA names. ie. when displaying alignment &quot;Met&quot; is used instead of &quot; M &quot;</dd>
</dl> <h2>TRANSLATION OPTIONS</h2>
<dl> 
<dt><b>--geneticcode &lt;code&gt;</b></dt> 
<dd>Specify an alternative genetic code. The default code (1) is the standard genetic code. Other genetic codes may be specified by in shorthand or longhand form. <p>In shorthand form, a number between 1 and 23 is used to specify one of 17 built-in genetic code variants. These are genetic code variants taken from:</p> <p><b>http://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi</b></p> <p>These are:</p> </dd>
</dl>
 <dl> 
<dt><b>1</b></dt> 
<dd>The Standard Code</dd> 
<dt><b>2</b></dt> 
<dd>The Vertebrate Mitochondrial Code</dd> 
<dt><b>3</b></dt> 
<dd>The Yeast Mitochondrial Code</dd> 
<dt><b>4</b></dt> 
<dd>The Mold, Protozoan, and Coelenterate Mitochondrial Code and the Mycoplasma/Spiroplasma Code</dd> 
<dt><b>5</b></dt> 
<dd>The Invertebrate Mitochondrial Code</dd> 
<dt><b>6</b></dt> 
<dd>The Ciliate, Dasycladacean and Hexamita Nuclear Code</dd> 
<dt><b>9</b></dt> 
<dd>The Echinoderm and Flatworm Mitochondrial Code</dd> 
<dt><b>10</b></dt> 
<dd>The Euplotid Nuclear Code</dd> 
<dt><b>11</b></dt> 
<dd>The Bacterial and Plant Plastid Code</dd> 
<dt><b>12</b></dt> 
<dd>The Alternative Yeast Nuclear Code</dd> 
<dt><b>13</b></dt> 
<dd>The Ascidian Mitochondrial Code</dd> 
<dt><b>14</b></dt> 
<dd>The Alternative Flatworm Mitochondrial Code</dd> 
<dt><b>15</b></dt> 
<dd>Blepharisma Nuclear Code</dd> 
<dt><b>16</b></dt> 
<dd>Chlorophycean Mitochondrial Code</dd> 
<dt><b>21</b></dt> 
<dd>Trematode Mitochondrial Code</dd> 
<dt><b>22</b></dt> 
<dd>Scenedesmus obliquus mitochondrial Code</dd> 
<dt><b>23</b></dt> 
<dd>Thraustochytrium Mitochondrial Code&quot;,</dd>
</dl>
<p>In longhand form, a genetic code variant may be provided as a 64 byte string in TCAG order, eg. the standard genetic code in this form would be:</p>
<p>FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG</p>

 <h2>HSP CREATION OPTIONS</h2>
<dl> 
<dt><b>--hspfilter &lt;threshold&gt;</b></dt> 
<dd>Use aggressive HSP filtering to speed up heuristic searches. The threshold specifies the number of HSPs centred about a point in the query which will be stored. Any lower scoring HSPs will be discarded. This is an experimental option to handle speed problems caused by some sequences. A value of about 100 seems to work well.</dd> 
<dt><b>--useworddropoff &lt;boolean&gt;</b></dt> 
<dd>When this is TRUE, the score threshold for admitting words into the word neighbourhood is set to be the initial word score minus the word threshold (see below). This strategy is designed to prevent restricting the word SSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG When this is FALSE, the word threshold is taken to be an absolute value.</dd> 
<dt><b>--seedrepeat &lt;count&gt;</b></dt> 
<dd>The seedrepeat parameter sets the number of seeds which must be found on the same diagonal or reading frame before HSP extension will occur. Increasing the value for <b>--seedrepeat</b> will speed up searches, and is usually a better option than using longer word lengths, particularly when using the <b>exonerate-server</b> where increasing word lengths requires recomputing the index, and greater increases memory requirements.</dd> 
<dt><b>-w --dnawordlen &lt;bases&gt;</b></dt> 
 
<dt><b>-W --proteinwordlen &lt;residues&gt;</b></dt> 
 
<dt><b>-W --codonnwordlen &lt;bases&gt;</b></dt> 
<dd>The word length used for DNA, protein or codon words. When performing DNA vs protein comparisons, a the DNA wordlength will always (automatically) be triple the protein wordlength.</dd> 
<dt><b>--dnahspdropoff &lt;score&gt;</b></dt> 
 
<dt><b>--proteinhspdropoff &lt;score&gt;</b></dt> 
 
<dt><b>--codonhspdropoff &lt;score&gt;</b></dt> 
<dd>The amount by which an HSP score will be allowed to degrade during HSP extension. Separate threshold can be set for dna or protein comparisons.</dd> 
<dt><b>--dnahspthreshold &lt;score&gt;</b></dt> 
 
<dt><b>--proteinhspthreshold &lt;score&gt;</b></dt> 
 
<dt><b>--codonhspthreshold &lt;score&gt;</b></dt> 
<dd>The HSP score thresholds. An HSP must score at least this much before it will be reported or be used in preparation of a heuristic alignment.</dd> 
<dt><b>--dnawordlimit &lt;score&gt;</b></dt> 
 
<dt><b>--proteinwordlimit &lt;score&gt;</b></dt> 
 
<dt><b>--codonwordlimit &lt;score&gt;</b></dt> 
<dd>The threshold for admitting DNA or protein words into the word neighbourhood. The behaviour of this option is altered by the <b>--useworddropoff</b> option (see above).  </dd> 
<dt><b>--geneseed &lt;threshold&gt;</b></dt> 
<dd>Exclude HSPs from gapped alignment computation which cannot feature in a alignment containing at least one HSP scoring at least this threshold. <p>This option provides considerable speed up for gapped alignment computation, but may cause some very gap-rich alignments to be missed.</p> <p>It is useful when aligning similar sequences back onto genome quickly, eg. try --geneseed 250</p> </dd> 
<dt><b>--geneseedrepeat &lt;count&gt;</b></dt> 
<dd>The geneseedrepeat parameter is like the seedrepeat parameter, but is only applied when looking for the geneseed hsps. Using a larger value for <b>--geneseedrepeat</b> will speed up searches when the <b>--geneseed</b> parameter is also used. (experimental, implementation incomplete)</dd>
</dl> <h2>ALIGNMENT OPTIONS</h2>
<dl> 
<dt><b>--alignmentwidth &lt;width&gt;</b></dt> 
<dd>Width of alignment display. The default is 80.</dd> 
<dt><b>--forwardcoordinates &lt;boolean&gt;</b></dt> 
<dd>By default, all coordinates are reported on the forward strand. Setting this option to false reverts to the old behaviour (pre-0.8.3) whereby alignments on the reverse complement of a sequence are reported using coordinates on the reverse complement.</dd>
</dl> <h2>SUB-ALIGNMENT REGION OPTIONS</h2>
<dl> 
<dt><b>--quality &lt;percent&gt;</b></dt> 
<dd>This option excludes HSPs from BSDP when their components outside of the SARs fall below this quality threshold.</dd>
</dl> <h2>SPLICE SITE PREDICTION OPTIONS</h2>
<dl> 
<dt><b>--splice3 &lt;path&gt;</b></dt> 
 
<dt><b>--splice5 &lt;path&gt;</b></dt> 
<dd>Provide a file containing a custom PSSM (position specific score matrix) for prediction of the intron splice sites. <p>The file format for splice data is simple: lines beginning with ´#´ are comments, a line containing just the word ´splice´ denotes the position of the splice site, and the other lines show the observed relative frequencies of the bases flanking the splice sites in the chosen organism (in ACGT order).</p> <p><b>Example 5' splice data file:</b></p>  <pre> # start of example 5' splice data
 # A C G T
 28 40  17  14
 59 14  13  14
  8  5  81   6
 splice
  0  0 100   0
  0  0   0 100
 54  2  42   2
 74  8  11   8
  5  6  85   4
 16 18  21  45
 # end of test 5' splice data

    </pre> <p><b>Example 3' splice data file:</b></p>  <pre> # start of example 3' splice data
 # A C G T
  10  31  14  44
   8  36  14  43
   6  34  12  48
   6  34   8  52
   9  37   9  45
   9  38  10  44
   8  44   9  40
   9  41   8  41
   6  44   6  45
   6  40   6  48
  23  28  26  23
   2  79   1  18
 100   0   0   0
   0   0 100   0
 splice
  28  14  47  11
 # end of example 3' splice data

    </pre>  </dd> 
<dt><b>--forcegtag &lt;boolean&gt;</b></dt> 
<dd>Only allow splice sites at gt....ag sites (or ct....ac sites when the gene is reversed) With this restriction in place, the splice site prediction scores are still used and allow tie breaking when there is more than one possible splice site.  </dd>
</dl> <h2>STRATEGIES FOR SPEED</h2>
<p>Keep all data on local disks.</p>
<p>Apply the highest acceptable score thresholds using a combination of --score, --percent and --bestn.</p>
<p>Repeat mask and dust the genomic (target) sequence. (Softmask these sequences and use --softmasktarget).</p>
<p>Increase the --fsmmemory option to allow more query multiplexing.</p>
<p>Increase the value for --seedrepeat</p>
<p>When using an alignment model containing introns, set --geneseed as high as possible.</p>
<p>If you are compiling exonerate yourself, see the README file supplied with the source code for details of compile-time optimisations.</p>
 <h2>STRATEGIES FOR SENSITIVITY</h2>
<p>Not documented yet.</p>
<p>Increase the word neighbourhood. Decrease the HSP threshold. Increase the SAR ranges. Run exhaustively.</p>
 <h2>ENVIRONMENT</h2>
<p>Not documented yet.</p>
 <h2>EXAMPLES</h2>
<p><b>exonerate cdna.fasta genomic.fasta</b></p>
<p>This simplest way in which exonerate may be used. By default, an ungapped alignment model will be used.</p>
<p><b>exonerate --exhaustive y --model est2genome cdna.fasta genomic.masked.fasta</b></p>
<p>Exhaustively align cdnas to genomic sequence. This will be much, much slower, but more accurate. This option causes exonerate to behave like EST_GENOME.</p>
<p><b>exonerate --exhaustive --model affine:local</b> <b>query.fasta target.fasta</b></p>
<p>If the affine:local model is used with exhaustive alignment, you have the Smith-Waterman algorithm.</p>
<p><b>exonerate --exhaustive --model affine:global</b> <b>protein.fasta protein.fasta</b></p>
<p>Switch to a global model, and you have Needleman-Wunsch.</p>
<p><b>exonerate --wordthreshold 1 --gapped no --showhsp yes protein.fasta genome.fasta</b></p>
<p>Generate ungapped Protein:DNA alignments</p>
<p><b>exonerate --model coding2coding --score 1000 --bigseq yes --proteinhspthreshold 90 chr21.fa chr22.fa</b></p>
<p>Perform quick-and-dirty translated pairwise alignment of two very large DNA sequences.</p>
<p>Many similar combinations should work. Try them out.</p>
 <h2>VERSION</h2>
<p>This documentation accompanies version 2.2.0 of the exonerate package.</p> <h2>AUTHOR</h2>
<p>Guy St.C. Slater. &lt;guy@ebi.ac.uk&gt;.</p>
<p>See the AUTHORS file accompanying the source code for a list of contributors.</p> <h2>AVAILABILITY</h2>
<p>This source code for the exonerate package is available under the terms of the GNU <i>general</i> public licence.</p>
<p>Please see the file COPYING which was distrubuted with this package, or http://www.gnu.org/licenses/gpl.txt for details.</p>
<p>This package has been developed as part of the ensembl project. Please see http://www.ensembl.org/ for more information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-exonerate-server/">exonerate-server</a></b>(1), <b><a href="/docs/linux/man/1-ipcress/">ipcress</a></b>(1), <b>blast</b>(1L).</p>
