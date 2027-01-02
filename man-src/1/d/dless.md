---
title: "dless(1)"
name: "dless"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dless/"
description: "dless – Attempts to identify elements under selection in all species or in"
---

<p>dless – Attempts to identify elements under selection in all species or in</p> <h2>DESCRIPTION</h2>
<p>Attempts to identify elements under selection in all species or in some subset of species, based on a multiple alignment and a phylo-HMM. In particular, detects elements that have been under selection since the divergence of all species in the given set, that were &quot;born&quot; on some branch of the tree since their divergence and have been under selection since, or that were present in the common ancestor but &quot;died&quot; (ceased to be under selection) on some branch of the tree. Currently only detects negative selection, but extensions to detect positive selection as well are planned.</p>  <h2>OPTIONS</h2>
<p><b>--rho</b>, <b>-R</b> &lt;rho&gt;</p>
<dl> 
 
<dd>(default 0.3)</dd>
</dl>
<p><b>--transitions</b>, <b>-t</b> [~]&lt;mu&gt;,&lt;nu&gt;</p>
<dl> 
 
<dd>Set the transition probabilities of the two-state HMM using the specified values of &lt;mu&gt; and &lt;nu&gt; (both between 0 and 1).</dd>
</dl>
<p><b>--phi</b>, <b>-p</b> [~]&lt;phi&gt;</p>
<dl> 
 
<dd>(default 0.5)</dd>
</dl>
<p><b>--target-coverage</b>, <b>-C</b> [~]&lt;gamma&gt;</p>
<dl> 
 
<dd>(Alternative to transitions, use with <b>--expected-length</b>) Set the transition parameters such that the expected fraction of sites in conserved elements is &lt;gamma&gt; (betwen 0 and 1). This is a *prior* rather than *posterior* expectation and assumes stationarity of the state-transition process. This option causes the ratio mu/nu to be fixed at (1-gamma)/gamma, and together with <b>--expected-length</b>, completely defines the transition probabilities.</dd>
</dl>
<p><b>--expected-length</b>, <b>-E</b> [~]&lt;omega&gt;</p>
<dl> 
 
<dd>(Alternative to <b>--transitions</b>, use with <b>--target-coverage</b>) Set transition probabilities such that the (prior) expected length of a conserved element is &lt;omega&gt;. The parameter mu is set to 1/omega.</dd>
</dl>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
 
<dd>Alignment format (default is to guess format from file contents). Note that the program msa_view can be used for conversion.</dd>
</dl>
<p><b>--refseq</b>, <b>-M</b> &lt;fname&gt;</p>
<dl> 
 
<dd>(for use with <b>--msa-format</b> MAF) Read the complete text of the reference sequence from &lt;fname&gt; (FASTA format) and combine it with the contents of the MAF file to produce a complete, ordered representation of the alignment. The reference sequence of the MAF file is assumed to be the one that appears first in each block.</dd>
</dl>
<p><b>--refidx</b>, <b>-r</b> &lt;refseq_idx&gt; Use coordinate frame of specified sequence in output. Default</p>
<dl> 
 
<dd>value is 1, first sequence in alignment; 0 indicates coordinate frame of entire multiple alignment.</dd>
</dl>
<p><b>--seqname</b>, <b>-N</b> &lt;name&gt; Use specified string for 'seqname' (GFF) or 'chrom' field in output file. Default is obtained from input file name (double filename root, e.g., &quot;chr22&quot; if input file is &quot;chr22.35.ss&quot;).</p>
<p><b>--idpref</b>, <b>-P</b> &lt;name&gt; Use specified string as prefix of generated ids in output file. Can be used to ensure ids are unique. Default is obtained from input file name (single filename root, e.g., &quot;chr22.35&quot; if input file is &quot;chr22.35.ss&quot;).</p>
<p><b>--indel-model</b>, <b>-I</b> alpha,beta,tau[,alpha2,beta2,tau2]</p>
<dl> 
 
<dd>Use a simple model of insertions and deletions that assumes a known indel history and at most one indel per branch of the tree at any given position. The parameters alpha and beta are rates of insertion and deletion, respectively, per expected substitution per site, and the parameter tau is approximately the inverse of the expected indel length (see indelFit). If two sets are parameters are given the first will be used for nonconserved regions and the second for conserved regions. If <b>--indel-history</b> is not used, a history will be inferred on the fly using a simple parsimony algorithm.</dd>
</dl>
<p><b>--indel-history</b>, <b>-H</b> &lt;file.ih&gt;</p>
<dl> 
 
<dd>(for use with <b>--indel-model</b>) Use the specified indel history (see indelHistory).</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Show this help message and exit.</dd>
</dl>
