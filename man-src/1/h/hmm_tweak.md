---
title: "hmm_tweak(1)"
name: "hmm_tweak"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm_tweak/"
description: "hmm_tweak – Alter transition probabilities in an HMM definition file."
---

<p>hmm_tweak – Alter transition probabilities in an HMM definition file.</p> <h2>DESCRIPTION</h2>
<p>Alter transition probabilities in an HMM definition file. After specified operations are performed, transition probabilities are renormalized and the adjusted file is written to standard out. This program may be used multiple times in a pipe.</p> <h2>USAGE</h2>
<p>hmm_tweak [OPTIONS] &lt;file.hmm&gt; &lt;cmap.cm&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> &lt;cats&gt;</dt> 
<dd>Operate on transitions *from* states corresponding to the specified category names (default all) <b>-t</b> &lt;cats&gt; Operate on transitions *to* states corresponding to the specified category names (default all) <b>-m</b> &lt;fact&gt; Multiply transition probabilities by the specified factor.</dd>
</dl>
<p><b>-a</b> &lt;const&gt; Add the specified constant to transition probabilities. <b>-e</b> &lt;val&gt; Set transition probabilities equal to the specified value.</p>
<p><b>-i</b> &lt;icats&gt; Assume a phylo-HMM indel model for states corresponding to</p>
<dl> 
 
<dd>the specified category names. <b>-u</b> &lt;tree&gt; (Required with <b>-i</b>) Assume given tree topology (.nh file). <b>-F</b> &lt;gps&gt; (For use with <b>-i</b>) Operate on transitions from states corresp. to the specified gap-pattern numbers (ANDed with <b>-f</b>).</dd>
</dl>
<dl> 
<dt><b>-T</b> &lt;gps&gt;</dt> 
<dd>(For use with <b>-i</b>) Operate on transitions to states corresp. to the specified gap-pattern numbers (ANDed with <b>-t</b>). <b>-z</b> Equalize transition probabilities. Set all transition probabilities indicated by <b>-f</b>/-t/-F/-T to their overall average value. Options <b>-m</b> and/or <b>-a</b> can be used to adjust this average value. <b>-R</b> Restrict to successive transitions within a category range. <b>-y</b> Like <b>-z</b>, except compute separate averages for five classes of transitions, based on the gap patterns of the states involved: between null gap patterns, between equal non-null gap patterns, from null to non-null gap patterns, from non-null to null gap patterns, and all others. Useful with the indel model when training data is sparse (e.g., for splice-site states). Options <b>-m</b> and <b>-a</b> will be applied to transitions of the 3rd and 5th classes described.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help message.</dd>
</dl>
