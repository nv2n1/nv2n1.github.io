---
title: "gth(1)"
name: "gth"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gth/"
description: "gth – predict genome structures"
---

<p>gth – predict genome structures</p> <h2>SYNOPSIS</h2>
<pre><code>gth [option ...] -genomic file [...] -cdna file [...] -protein file [...]</code></pre><h2>DESCRIPTION</h2>
<p>Computes similarity-based gene structure predictions (spliced alignments) using cDNA/EST and/or protein sequences and assemble the resulting spliced alignments to consensus spliced alignments.</p> <h2>OPTIONS</h2>
<p><b>-genomic</b> &lt;file&gt;</p>
<p>specify input files containing genomic sequences (mandatory option)</p>
<p><b>-cdna</b> &lt;file&gt;</p>
<p>specify input files containing cDNA/EST sequences</p>
<p><b>-protein</b> &lt;file&gt;</p>
<p>specify input files containing protein sequences</p>
<p><b>-species</b> &lt;species&gt;</p>
<p>specify species to select splice site model which is most appropriate; possible species: &quot;human&quot; &quot;mouse&quot; &quot;rat&quot; &quot;chicken&quot; &quot;drosophila&quot; &quot;nematode&quot; &quot;fission_yeast&quot; &quot;aspergillus&quot; &quot;arabidopsis&quot; &quot;maize&quot; &quot;rice&quot; &quot;medicago&quot; default: undefined</p>
<p><b>-bssm</b></p>
<p>read bssm parameter from file in the path given by the environment variable BSSMDIR, default: undefined</p>
<p><b>-scorematrix</b></p>
<p>read amino acid substitution scoring matrix from file in the path given by the environment variable GTHDATADIR default: BLOSUM62</p>
<p><b>-translationtable</b></p>
<p>set the codon translation table used for codon translation in matching, DP, and output default: 1</p>
<p><b>-f</b></p>
<p>analyze only forward strand of genomic sequences default: no</p>
<p><b>-r</b></p>
<p>analyze only reverse strand of genomic sequences default: no</p>
<p><b>-cdnaforward</b></p>
<p>align only forward strand of cDNAs default: no</p>
<p><b>-frompos</b></p>
<p>analyze genomic sequence from this position requires -topos or -width; counting from 1 on default: 0</p>
<p><b>-topos</b></p>
<p>analyze genomic sequence to this position requires -frompos; counting from 1 on default: 0</p>
<p><b>-width</b></p>
<p>analyze only this width of genomic sequence requires -frompos default: 0</p>
<p><b>-v</b></p>
<p>be verbose default: no</p>
<p><b>-xmlout</b></p>
<p>show output in XML format default: no</p>
<p><b>-gff3out</b></p>
<p>show output in GFF3 format default: no</p>
<p><b>-md5ids</b></p>
<p>show MD5 fingerprints as sequence IDs default: no</p>
<p><b>-o</b></p>
<p>redirect output to specified file default: undefined</p>
<p><b>-gzip</b></p>
<p>write gzip compressed output file default: no</p>
<p><b>-bzip2</b></p>
<p>write bzip2 compressed output file default: no</p>
<p><b>-force</b></p>
<p>force writing to output file default: no</p>
<p><b>-skipalignmentout</b></p>
<p>skip output of spliced alignments default: no</p>
<p><b>-mincutoffs</b></p>
<p>show full spliced alignments i.e., cutoffs mode for leading and terminal bases is MINIMAL default: no</p>
<p><b>-showintronmaxlen</b></p>
<p>set the maximum length of a fully shown intron If set to 0, all introns are shown completely default: 120</p>
<p><b>-minorflen</b></p>
<p>set the minimum length of an ORF to be shown default: 64</p>
<p><b>-startcodon</b></p>
<p>require than an ORF must begin with a start codon default: no</p>
<p><b>-finalstopcodon</b></p>
<p>require that the final ORF must end with a stop codon default: no</p>
<p><b>-showseqnums</b></p>
<p>show sequence numbers in output default: no</p>
<p><b>-pglgentemplate</b></p>
<p>show genomic template in PGL lines (switch off for backward compatibility) default: yes</p>
<p><b>-gs2out</b></p>
<p>output in old GeneSeqer2 format default: no</p>
<p><b>-maskpolyatails</b></p>
<p>mask poly(A) tails in cDNA/EST files default: no</p>
<p><b>-proteinsmap</b></p>
<p>specify smap file used for protein files default: protein</p>
<p><b>-noautoindex</b></p>
<p>do not create indices automatically except for the .dna.* files used for the DP. existence is not tested before an index is actually used! default: no</p>
<p><b>-createindicesonly</b></p>
<p>stop program flow after the indices have been created default: no</p>
<p><b>-skipindexcheck</b></p>
<p>skip index check (in preprocessing phase) default: no</p>
<p><b>-minmatchlen</b></p>
<p>specify minimum match length (cDNA matching) default: 20</p>
<p><b>-seedlength</b></p>
<p>specify the seed length (cDNA matching) default: 18</p>
<p><b>-exdrop</b></p>
<p>specify the Xdrop value for edit distance extension (cDNA matching) default: 2</p>
<p><b>-prminmatchlen</b></p>
<p>specify minimum match length (protein matches) default: 24</p>
<p><b>-prseedlength</b></p>
<p>specify seed length (protein matching) default: 10</p>
<p><b>-prhdist</b></p>
<p>specify Hamming distance (protein matching) default: 4</p>
<p><b>-online</b></p>
<p>run the similarity filter online without using the complete index (increases runtime) default: no</p>
<p><b>-inverse</b></p>
<p>invert query and index in vmatch call default: no</p>
<p><b>-exact</b></p>
<p>use exact matches in the similarity filter default: no</p>
<p><b>-gcmaxgapwidth</b></p>
<p>set the maximum gap width for global chains defines approximately the maximum intron length set to 0 to allow for unlimited length in order to avoid false-positive exons (lonely exons) at the sequence ends, it is very important to set this parameter appropriately! default: 1000000</p>
<p><b>-gcmincoverage</b></p>
<p>set the minimum coverage of global chains regarding to the reference sequence default: 50</p>
<p><b>-paralogs</b></p>
<p>compute paralogous genes (different chaining procedure) default: no</p>
<p><b>-enrichchains</b></p>
<p>enrich genomic sequence part of global chains with additional matches default: no</p>
<p><b>-introncutout</b></p>
<p>enable the intron cutout technique default: no</p>
<p><b>-fastdp</b></p>
<p>use jump table to increase speed of DP calculation default: no</p>
<p><b>-autointroncutout</b></p>
<p>set the automatic intron cutout matrix size in megabytes and enable the automatic intron cutout technique default: 0</p>
<p><b>-icinitialdelta</b></p>
<p>set the initial delta used for intron cutouts default: 50</p>
<p><b>-iciterations</b></p>
<p>set the number of intron cutout iterations default: 2</p>
<p><b>-icdeltaincrease</b></p>
<p>set the delta increase during every iteration default: 50</p>
<p><b>-icminremintronlen</b></p>
<p>set the minimum remaining intron length for an intron to be cut out default: 10</p>
<p><b>-nou12intronmodel</b></p>
<p>disable the U12-type intron model default: no</p>
<p><b>-u12donorprob</b></p>
<p>set the probability for perfect U12-type donor sites default: 0.99</p>
<p><b>-u12donorprob1mism</b></p>
<p>set the prob. for U12-type donor w. 1 mismatch default: 0.90</p>
<p><b>-probies</b></p>
<p>set the initial exon state probability default: 0.50</p>
<p><b>-probdelgen</b></p>
<p>set the genomic sequence deletion probability default: 0.03</p>
<p><b>-identityweight</b></p>
<p>set the pairs of identical characters weight default: 2.00</p>
<p><b>-mismatchweight</b></p>
<p>set the weight for mismatching characters default: -2.00</p>
<p><b>-undetcharweight</b></p>
<p>set the weight for undetermined characters default: 0.00</p>
<p><b>-deletionweight</b></p>
<p>set the weight for deletions default: -5.00</p>
<p><b>-dpminexonlen</b></p>
<p>set the minimum exon length for the DP default: 5</p>
<p><b>-dpminintronlen</b></p>
<p>set the minimum intron length for the DP default: 50</p>
<p><b>-shortexonpenal</b></p>
<p>set the short exon penalty default: 100.00</p>
<p><b>-shortintronpenal</b></p>
<p>set the short intron penalty default: 100.00</p>
<p><b>-wzerotransition</b></p>
<p>set the zero transition weights window size default: 80</p>
<p><b>-wdecreasedoutput</b></p>
<p>set the decreased output weights window size default: 80</p>
<p><b>-leadcutoffsmode</b></p>
<p>set the cutoffs mode for leading bases can be either RELAXED, STRICT, or MINIMAL default: RELAXED</p>
<p><b>-termcutoffsmode</b></p>
<p>set the cutoffs mode for terminal bases can be either RELAXED, STRICT, or MINIMAL default: STRICT</p>
<p><b>-cutoffsminexonlen</b></p>
<p>set the cutoffs minimum exon length default: 5</p>
<p><b>-scoreminexonlen</b></p>
<p>set the score minimum exon length default: 50</p>
<p><b>-minaveragessp</b></p>
<p>set the minimum average splice site prob. default: 0.50</p>
<p><b>-duplicatecheck</b></p>
<p>criterion used to check for spliced alignment duplicates, choose from none|id|desc|seq|both default: both</p>
<p><b>-minalignmentscore</b></p>
<p>set the minimum alignment score for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxalignmentscore</b></p>
<p>set the maximum alignment score for spliced alignments to be included into the set of spliced alignments default: 1.00</p>
<p><b>-mincoverage</b></p>
<p>set the minimum coverage for spliced alignments to be included into the set of spliced alignments default: 0.00</p>
<p><b>-maxcoverage</b></p>
<p>set the maximum coverage for spliced alignments to be included into the set of spliced alignments default: 9999.99</p>
<p><b>-intermediate</b></p>
<p>stop after calculation of spliced alignments and output results in reusable XML format. Do not process this output yourself, use the ``normal'' XML output instead! default: no</p>
<p><b>-sortags</b></p>
<p>sort alternative gene structures according to the weighted mean of the average exon score and the average splice site probability default: no</p>
<p><b>-sortagswf</b></p>
<p>set the weight factor for the sorting of AGSs default: 1.00</p>
<p><b>-exondistri</b></p>
<p>show the exon length distribution default: no</p>
<p><b>-introndistri</b></p>
<p>show the intron length distribution default: no</p>
<p><b>-refseqcovdistri</b></p>
<p>show the reference sequence coverage distribution default: no</p>
<p><b>-first</b></p>
<p>set the maximum number of spliced alignments per genomic DNA input. Set to 0 for unlimited number. default: 0</p>
<p><b>-help</b></p>
<p>display help for basic options and exit</p>
<p><b>-help+</b></p>
<p>display help for all options and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
