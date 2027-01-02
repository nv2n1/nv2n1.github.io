---
title: "makeHKY(1)"
name: "makehky"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makehky/"
description: "makeHKY – Generates an HKY tree model, given kappa (the transition/transversion"
---

<p>makeHKY – Generates an HKY tree model, given kappa (the transition/transversion</p> <h2>DESCRIPTION</h2>
<p>Generates an HKY tree model, given kappa (the transition/transversion rate ratio). The equilibrium base composition and either a branch length or a complete tree can be specified by the options described below.</p> <h2>OPTIONS</h2>
<p><b>--gc</b>, <b>-g</b> &lt;val&gt;</p>
<dl> 
 
<dd>Define base composition according to specified G+C composition, assuming P(A)=P(T) and P(C)=P(G). Default is 0.4.</dd>
</dl>
<p><b>--pi</b>, <b>-p</b> &lt;pi_A,pi_C,pi_G,pi_T&gt; Override <b>--gc</b> and define base composition explicitly. Values will be renormalized to ensure they sum exactly to one.</p>
<p><b>--branch-length</b>, <b>-t</b> &lt;val&gt;</p>
<dl> 
 
<dd>Assume a tree consisting of a single branch of specified length. Default value is 1.</dd>
</dl>
<p><b>--tree</b>, <b>-T</b> &lt;tree.nh&gt; Override <b>--branch-length</b> and use specified tree.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Display this help message and exit.</dd>
</dl>
