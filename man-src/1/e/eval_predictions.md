---
title: "eval_predictions(1)"
name: "eval_predictions"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eval_predictions/"
description: "eval_predictions – Compares predicted genes with \"real\" (or annotated) genes."
---

<p>eval_predictions – Compares predicted genes with &quot;real&quot; (or annotated) genes.</p> <h2>SYNOPSIS</h2>
<pre><code>eval_predictions -r &lt;real_fname_list&gt; -p &lt;pred_fname_list&gt; -l &lt;seq_len_list&gt; [OPTIONS]</code></pre><h2>DESCRIPTION:</h2>
<p>Compares predicted genes with &quot;real&quot; (or annotated) genes. Reports standard measures of prediction quality. The following measures are reported:</p>
<dl> 
 
<dd>- nucleotide sensitivity (Sn)</dd> 
 
<dd>- nucleotide specificity (Sp)</dd> 
 
<dd>- approximate correlation (AC)</dd> 
 
<dd>- correlation coefficient (CC)</dd> 
 
<dd>- exon sensitivity (ESn)</dd> 
 
<dd>- exon specificity (ESp)</dd> 
 
<dd>- proportion of real exons correctly predicted (CRa)</dd> 
 
<dd>- proportion of real exons partially predicted (PCa)</dd> 
 
<dd>- proportion of real exons with overlapping predictions (OLa)</dd> 
 
<dd>- missed exons (ME)</dd> 
 
<dd>- proportion of predicted exons that are correct (CRp)</dd> 
 
<dd>- proportion of predicted exons that are partially correct (PCp)</dd> 
 
<dd>- proportion of predicted exons that overlap real ones (OLp)</dd> 
 
<dd>- wrong exons (WE)</dd>
</dl>
<p>All quantities are computed as described in &quot;Evaluation of Gene-Finding Programs on Mammalian Sequences,&quot; by Rogic et al. (Genome Research 11:817-832). Note that CRa + PCa + OLa + ME = 1 and CRp + PCp + OLp + WE = 1. Note also that each set (predicted and real) should consist of non-overlapping groups of features (see 'refeature').</p> <h2>OPTIONS</h2>
<p><b>-r</b> &lt;real_fname_list&gt;</p>
<dl> 
 
<dd>(required) List of names of files defining real genes (GFF).</dd>
</dl>
<p><b>-p</b> &lt;pred_fname_list&gt;</p>
<dl> 
 
<dd>(required) List of names of files defining predicted genes (GFF). Must correspond in order to &lt;real_fname_list&gt;.</dd>
</dl>
<p><b>-l</b> &lt;seq_len_list&gt; (required) List of lengths of sequences. Needed to compute</p>
<dl> 
 
<dd>certain nucleotide-level statistics.</dd>
</dl>
<p><b>-f</b> &lt;feat_list&gt;</p>
<dl> 
<dt>List of names of all features denoting exon regions.</dt> 
<dd>By</dd>
<dd>default, equal to the single name &quot;CDS&quot;.</dd></dl>
<p><b>-d</b> &lt;fname_prefix&gt; Dump full coords of correct, partially correct, wrong, missed, and overlapping exons to a set of files having the specified file name prefix.</p>
<p><b>-n</b> &lt;nbases&gt; Also report stats on &quot;nearly correct&quot; exons, that is, incorrect exons whose boundaries are within &lt;nbases&gt; of being correct. Columns will be labeled &quot;NCa&quot; and &quot;NCp&quot;.</p>
<p><b>-h</b> Print this help message.</p>
<p>NOTE: be sure stop codons are included in CDSs in both the predicted and real sets, or in neither set.</p>
