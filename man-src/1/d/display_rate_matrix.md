---
title: "display_rate_matrix(1)"
name: "display_rate_matrix"
section: "1"
letter: "d"
url: "/docs/linux/man/1-display_rate_matrix/"
description: "display_rate_matrix – this tool is part of the PHAST suite"
---

<p>display_rate_matrix – this tool is part of the PHAST suite</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b> &lt;t&gt;: Output P(t) = exp(Qt) instead of Q.</dt> 
<dd>Requires t &gt;= 0.</dd>
<dd>Use &quot;-t A&quot; to output a matrix for each branch of the tree.</dd></dl>
<dl> 
<dt><b>-f</b>:</dt> 
<dd>Show equilibrium frequencies as an additional table row. In list node they are shown with first tuple being -.</dd> 
<dt><b>-e</b>:</dt> 
<dd>Show &quot;exchangeabilities&quot; instead of raw matrix elements (that is, divide each element by the equilibrium frequency of its column). Not available with <b>-t</b>.</dd> 
<dt><b>-d</b>:</dt> 
<dd>Suppress printing of elements on main diagonal.</dd> 
<dt><b>-L</b>:</dt> 
<dd>Format table for typesetting with LATEX. Incompatible with <b>-l</b>.</dd> 
<dt><b>-l</b>:</dt> 
<dd>Show matrix elements as a list rather than as a table. When <b>-t</b> is not specified (rate matrix case), only off-diagonal elements will be printed.</dd> 
<dt><b>-i</b>:</dt> 
<dd>(For use with <b>-l</b> only) Report whether each substitution is a transition or a transversion.</dd> 
<dt><b>-z</b>:</dt> 
<dd>(For use with <b>-l</b>) Report elements equal to zero (omitted by default, except with <b>-t</b>). Implied by <b>-a</b>.</dd> 
<dt><b>-S</b>:</dt> 
<dd>(For use with <b>-l</b>) Assume a symmetric matrix and report half as many lines. Useful with <b>-e</b>.</dd> 
<dt><b>-E</b>:</dt> 
<dd>(for use with <b>-l</b>) Print rates and probabilities in scientific notation (format %e instead of %f).</dd> 
<dt><b>-a</b>:</dt> 
<dd>(Requires a model of order 3). Replace a matrix of codon substitution rates with the induced matrix of amino acid substitution rates, according to the universal genetic code. See Yang, Nielsen, and Hasegawa, 1998.</dd> 
<dt><b>-s</b>:</dt> 
<dd>(For use with <b>-a</b>) Include stop codons (by default suppressed).</dd>
</dl>
<p><b>-M</b> &lt;f&gt;: (For use with <b>-l</b> only; implies <b>-a</b>) Read an amino-acid</p>
<dl> 
 
<dd>substitution matrix from file &lt;f&gt; and report values from this matrix with the induced amino acid substitution rates. Matrix should be in the format used by BLAST (as produced by the NCBI &quot;pam&quot; program)</dd>
</dl>
<dl> 
<dt><b>-N</b> &lt;f&gt;</dt> 
<dd>Like <b>-M</b> but for matrices in the format used by the PAML package for amino acid substitution and rate matrices.</dd> 
<dt><b>-A</b> &lt;f&gt;: (For use with <b>-l</b> only and not with <b>-M</b>/-N)</dt> 
<dd>Read alternative</dd>
<dd>substitution scores from file &lt;f&gt; and report values in output. File &lt;f&gt; should have three columns: a &quot;from&quot; tuple, a &quot;to&quot; tuple, and a real-valued score. Substitutions not listed will be given null scores and reported as &quot;NA&quot;.</dd></dl>
<dl> 
<dt><b>-B</b> &lt;f&gt;</dt> 
<dd>Like <b>-A</b> but compares to rates of a single-nucleotide model (order 1). File &lt;f&gt; should be a standard tree model (.mod) file.</dd> 
<dt><b>-C</b></dt> 
<dd>Report context-dependent transition/transversion rates, as shown in Tables 2 and 3 of Morton et al., JME 45:227-231, 1997. Requires a model of order 3 with a DNA alphabet.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help message.</dd>
</dl>
