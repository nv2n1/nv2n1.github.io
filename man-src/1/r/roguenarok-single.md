---
title: "roguenarok-single(1)"
name: "roguenarok-single"
section: "1"
letter: "r"
url: "/docs/linux/man/1-roguenarok-single/"
description: "roguenarok-single – implements the RogueNaRok algorithm for rogue taxon identification (single core version)"
---

<p>roguenarok-single – implements the RogueNaRok algorithm for rogue taxon identification (single core version)</p> <h2>DESCRIPTION</h2>
<p>ERROR: Please specify a file containing bootstrap trees via <b>-i</b>.</p>
<p>This is RogueNaRok version 1.0 released by Andre J. Aberer in 2011-10-25.</p>
<p>This program implements the RogueNaRok algorithm for rogue taxon identification.</p>
<p>SYNTAX: RogueNaRok <b>-i</b> &lt;bootTrees&gt; <b>-n</b> &lt;runId&gt; [-x &lt;excludeFile&gt;] [-c &lt;threshold&gt;] [-b] [-s &lt;dropsetSize&gt;] [-w &lt;workingDir&gt;] [-h]</p>
<dl> 
 
<dd>OBLIGATORY:</dd>
</dl>
<p><b>-i</b> &lt;bootTrees&gt;</p>
<dl> 
 
<dd>A collection of bootstrap trees.</dd>
</dl>
<p><b>-n</b> &lt;runId&gt;</p>
<dl> 
 
<dd>An identifier for this run.</dd> 
 
<dd>OPTIONAL:</dd>
</dl>
<p><b>-t</b> &lt;bestKnownTree&gt;</p>
<dl> 
 
<dd>If a single best-known tree (such as an ML or MP tree) is provided, RogueNaRok optimizes the bootstrap support in this best-known tree (still drawn from the bootstrap trees). The threshold parameter is ignored.</dd>
</dl>
<p><b>-x</b> &lt;excludeFile&gt;</p>
<dl> 
 
<dd>taxa in this file (one taxon per line) will not be considered for pruning.</dd>
</dl>
<p><b>-c</b> &lt;threshold&gt;</p>
<dl> 
 
<dd>A threshold or mode for the consensus tree that is</dd> 
 
<dd>optimized. Specify a value between 50 (majority rule consensus) and 100 (strict consensus) or MR (for the extended majority rule consensus). Note that rogue taxa identified with respect to different thresholds can vary substantially. DEFAULT: MR consensus</dd>
</dl>
<p><b>-b</b></p>
<dl> 
 
<dd>Instead of trying to maximize the support in the consensus tree, the RogueNaRok will try to maximize the number of bipartition in the final tree by pruning taxa. DEFAULT: off</dd>
</dl>
<p><b>-L</b> &lt;factor&gt;</p>
<dl> 
 
<dd>a weight factor to penalize for dropset size. Factor=1 is Pattengale's criterion. The higher the value, the more conservative the algorithm is in pruning taxa. DEFAULT: 0.0 (=RBIC)</dd>
</dl>
<p><b>-s</b> &lt;dropsetSize&gt;</p>
<dl> 
 
<dd>maximum size of dropset per iteration. If dropsetSize == n, then RogueNaRok will test in each iteration which tuple of n taxa increases optimality criterion the most and prunes taxa accordingly. This improves the result, but runtimes will increase at least linearly. DEFAULT: 1</dd>
</dl>
<p><b>-w</b> &lt;workDir&gt;</p>
<dl> 
 
<dd>A working directory where output files are created.</dd>
</dl>
<p><b>-T</b> &lt;num&gt;</p>
<dl> 
 
<dd>Execute RogueNaRok in parallel with &lt;num&gt; threads. You need to compile the program for parallel execution first.</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>This help file.</dd>
</dl>
<p>MINIMAL EXAMPLE: ./RogueNaRok <b>-i</b> &lt;bootstrapTreeFile&gt; <b>-n</b> run1</p> <h2>AUTHOR</h2>
<p>This manpage was written by Nilesh Patra for the Debian distribution and can be used for any other usage of the program.</p>
