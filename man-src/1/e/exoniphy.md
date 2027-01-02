---
title: "exoniphy(1)"
name: "exoniphy"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exoniphy/"
description: "exoniphy – Prediction of evolutionarily conserved protein-coding exons using Required argument <msa_fname> must be a multiple alignment file, in one of several possible formats (see --msa-format)."
---

<p>exoniphy – Prediction of evolutionarily conserved protein-coding exons using Required argument &lt;msa_fname&gt; must be a multiple alignment file, in one of several possible formats (see <b>--msa-format</b>).</p> <h2>DESCRIPTION</h2>
<p>Prediction of evolutionarily conserved protein-coding exons using a phylogenetic hidden Markov model (phylo-HMM). By default, a model definition and model parameters are used that are appropriate for exon prediction in human DNA, based on human/mouse/rat alignments and a 60-state HMM. Using the <b>--hmm</b>, <b>--tree-models</b>, and <b>--catmap</b> options, however, it is possible to define alternative phylo-HMMs, e.g., for different sets of species and different phylogenies, or for prediction of exon pairs or complete gene structures.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd>(Model definition and model parameters)</dd>
</dl>
<p><b>--hmm</b>, <b>-H</b> &lt;fname&gt;</p>
<dl> 
 
<dd>Name of HMM file defining states and transition probabilities. By default, the 60-state HMM described in Siepel &amp; Haussler (2004) is used, with transition probabilities appropriate for mammalian genomes (estimated as described in that paper).</dd>
</dl>
<p><b>--tree-models</b>, <b>-m</b> &lt;fname_list&gt; List of tree model (*.mod) files, one for each state in the HMM. Order of models must correspond to order of states in HMM file. By default, a set of models appropriate for human, mouse, and rat are used (estimated as described in Siepel &amp; Haussler, 2004).</p>
<p><b>--catmap</b>, <b>-c</b> &lt;fname&gt;|&lt;string&gt;</p>
<dl> 
<dt>Mapping of feature types to category numbers.</dt> 
<dd>Can give either</dd>
<dd>a filename or an &quot;inline&quot; description of a simple category map, e.g., <b>--catmap</b> &quot;NCATS = 3 ; CDS 1-3&quot;. By default, a category map is used that is appropriate for the 60-state HMM mentioned above.</dd></dl>
<p><b>--extrapolate</b>, <b>-e</b> &lt;phylog.nh&gt; | default Extrapolate to a larger set of species based on the given phylogeny (Newick-format). The trees in the given tree models (*.mod files) must be subtrees of the larger phylogeny. For each tree model M, a copy will be created of the larger phylogeny, then scaled such that the total branch length of the subtree corresponding to M's tree equals the total branch length of M's tree; this new version will then be used in place of M's tree. (Any species name present in this tree but not in the data will be ignored.) If the string &quot;default&quot; is given instead of a filename, then a phylogeny for 25 vertebrate species, estimated from sequence data for Target 1 (CFTR) of the NISC Comparative Sequencing Program (Thomas et al., 2003), will be assumed.</p>
<p><b>--data-path</b>, <b>-D</b> &lt;path&gt;</p>
<dl> 
 
<dd>Path to the directory with phast data. Exoniphy default models should be in &lt;path&gt;/exoniphy/. Default is set at compile time.</dd> 
 
<dd>(Input and output)</dd>
</dl>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
<dt>File format of input alignment.</dt> 
<dd>Default is to guess alignment</dd>
<dd>format from file contents.</dd></dl>
<p><b>--score</b>, <b>-S</b> Report log-odds scores for predictions, equal to their log total probability under an exon model minus their log total probability under a background model. The exon model can be altered using <b>--cds-types</b> and <b>--signal-types</b> and the background model can be altered using <b>--backgd-types</b> (see below).</p>
<p><b>--seqname</b>, <b>-s</b> &lt;name&gt;</p>
<dl> 
 
<dd>Use specified string as &quot;seqname&quot; field in GFF output. Default is obtained from input file name (double filename root, e.g., &quot;chr22&quot; if input file is &quot;chr22.35.ss&quot;).</dd>
</dl>
<p><b>--idpref</b>, <b>-p</b> &lt;name&gt;</p>
<dl> 
 
<dd>Use specified string as prefix of generated ids in GFF output. Can be used to ensure ids are unique. Default is obtained from input file name (single filename root, e.g., &quot;chr22.35&quot; if input file is &quot;chr22.35.ss&quot;).</dd>
</dl>
<p><b>--grouptag</b>, <b>-g</b> &lt;tag&gt; Use specified string as the tag denoting groups in GFF output (default is &quot;transcript_id&quot;).</p>
<p><b>--alias</b>, <b>-A</b> &lt;alias_def&gt;</p>
<dl> 
 
<dd>Alias names in input alignment according to given definition, e.g., &quot;hg17=human; mm5=mouse; rn3=rat&quot;. Useful with default tree models and with <b>--extrapolate</b>. (Default models use generic common names such as &quot;human&quot;, &quot;mouse&quot;, and &quot;rat&quot;. This option allows a mapping to be established between the leaves of trees in these files and the sequences of an alignment that uses an alternative naming convention.)</dd> 
 
<dd>(Altering the states and transition probabilities of the HMM)</dd>
</dl>
<p><b>--no-cns</b>, <b>-x</b></p>
<dl> 
 
<dd>Eliminate the state/category for conserved noncoding sequence from the default HMM and category map. Ignored if non-default HMM and category map are selected.</dd>
</dl>
<p><b>--reflect-strand</b>, <b>-U</b></p>
<dl> 
 
<dd>Given an HMM describing the forward strand, create a larger HMM that allows for features on both strands by &quot;reflecting&quot; the HMM about all states associated with background categories (see <b>--backgd-cats</b>). The new HMM will be used for predictions on both strands. If the default HMM is used, then this option will be used automatically.</dd>
</dl>
<p><b>--bias</b>, <b>-b</b> &lt;val&gt;</p>
<dl> 
 
<dd>Set &quot;coding bias&quot; equal to the specified value (default <b>-3</b>.33 if default HMM is used, 0 otherwise). The coding bias is added to the log probabilities of transitions from background states to non-background states (see <b>--backgd-cats</b>), then all transition probabilities are renormalized. If the coding bias is positive, then more predictions will tend to be made and sensitivity will tend to improve, at some cost to specificity; if it is negative, then fewer predictions will tend to be made, and specificity will tend to improve, at some cost to sensitivity.</dd>
</dl>
<p><b>--sens-spec</b>, <b>-Y</b> &lt;fname-root&gt; Make predictions for a range of different coding biases (see <b>--bias</b>), and write results to files with given filename root. This allows the sensitivity/specificity tradeoff to be examined. The range is fixed at <b>-20</b> to 10, and 10 different sets of predictions are produced. (Feature types)</p>
<p><b>--backgd-types</b>, <b>-B</b> &lt;list&gt;</p>
<dl> 
 
<dd>Feature types to be considered &quot;background&quot; (default value: &quot;background,CNS&quot;). Affects <b>--reflect-strand</b>, <b>--score</b>, and <b>--bias</b>.</dd>
</dl>
<p><b>--cds-types</b>, <b>-C</b> &lt;list&gt;</p>
<dl> 
 
<dd>(for use with <b>--score</b>) Feature types that represent protein-coding regions (default value: &quot;CDS&quot;).</dd>
</dl>
<p><b>--signal-types</b>, <b>-L</b> &lt;list&gt; (for use with <b>--score</b>) Types of features to be considered &quot;signals&quot; during scoring (default value: &quot;start_codon,stop_codon,5'splice,3'splice,prestart,cds5'ss,cds3'ss&quot;). One score is produced for a CDS feature (as defined by <b>--cds-types</b>) and the adjacent signal features; the score is then assigned to the CDS feature.</p>
<dl> 
 
<dd>(Indels)</dd>
</dl>
<p><b>--indels</b>, <b>-I</b></p>
<dl> 
 
<dd>Use the indel model described in Siepel &amp; Haussler (2004).</dd>
</dl>
<p><b>--no-gaps</b>, <b>-W</b> &lt;list&gt; Prohibit gaps in sites of the specified categories (gaps result in emission probabilities of zero). If the default category map is used (see <b>--catmap</b>), then gaps are prohibited in start and stop codons and at the canonical GT and AG positions of splice sites (with or without <b>--indels</b>). In all other cases, the default behavior is to treat gaps as missing data, or to address them with the indel model (<b>--indels</b>).</p>
<p><b>--require-informative</b>, <b>-N</b> &lt;list&gt;</p>
<dl> 
 
<dd>Require &quot;informative&quot; columns (i.e., columns with more than two non-missing-data characters, excluding sequences specified by <b>--not-informative</b>) in the given categories (list by name or number). Non-informative columns will be given emission probabilities of zero. If the default category map is used (see <b>--catmap</b>), then this option applies automatically to CDSs, start and stop codons, and the canonical GT and AG positions of splice sites. Note that alignment gaps *are* considered informative; the way they are handled is defined by <b>--indels</b> and <b>--no-gaps</b>.</dd>
</dl>
<p><b>--not-informative</b>, <b>-n</b> &lt;list&gt;</p>
<dl> 
 
<dd>Do not consider the specified sequences (listed by name) when deciding whether a column is informative. This option can be useful when sequences are present that are very close to the reference sequence and thus do not contribute much in the way of phylogenetic information. E.g., one might use &quot;--not-informative chimp&quot; with a human-referenced multiple alignment including chimp sequence.</dd> 
 
<dd>(Other)</dd>
</dl>
<p><b>--quiet</b>, <b>-q</b></p>
<dl> 
 
<dd>Proceed quietly (without messages to stderr).</dd>
</dl>
<p><b>--help</b> <b>-h</b> Print this help message.</p>
<p>REFERENCES: A. Siepel and D. Haussler. 2004. Computational identification of evolutionarily conserved exons. Proc. 8th Annual Int'l Conf.</p>
<dl> 
 
<dd>on Research in Computational Biology (RECOMB '04), pp. 177-186. J. Thomas et al. 2003. Comparative analyses of multi-species sequences from targeted genomic regions. Nature 424:788-793.</dd>
</dl>
