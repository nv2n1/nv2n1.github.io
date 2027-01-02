---
title: "trees-consensus(1)"
name: "trees-consensus"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trees-consensus/"
description: "trees-consensus – Find consensus trees and supported splits."
---

<p><b>trees-consensus</b> - Find consensus trees and supported splits.</p> <h2>SYNOPSIS</h2>
<pre><code>trees-consensus [OPTIONS] sampled-trees [sampled-trees ... sampled-trees]</code></pre><h2>DESCRIPTION</h2>
<p>Find consensus trees and supported splits.</p> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message.</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd> 
<dt><b>-s</b> <i>arg</i> (=10%), <b>–skip</b> <i>arg</i> (=10%)</dt> 
<dd>Number of trees to skip.</dd> 
<dt><b>-u</b> <i>arg</i>, <b>–until</b> <i>arg</i></dt> 
<dd>Read until this number of trees.</dd> 
<dt><b>-m</b> <i>arg</i>, <b>–max</b> <i>arg</i></dt> 
<dd>Thin tree samples down to this number of trees.</dd> 
<dt><b>-x</b> <i>arg</i> (=1), <b>–subsample</b> <i>arg</i> (=1)</dt> 
<dd>Factor by which to subsample.</dd> 
<dt><b>-i</b> <i>arg</i>, <b>–ignore</b> <i>arg</i></dt> 
<dd>Comma-separated list of taxa to ignore.</dd>
</dl> <h2>REPORTING OPTIONS:</h2>
<dl> 
<dt><b>–map-trees</b> <i>arg</i> (=1)</dt> 
<dd>Only report the top <i>arg</i> trees per file.</dd> 
<dt><b>–min-support</b> <i>arg</i> (=0.25)</dt> 
<dd>Minimum threshold PP for splits.</dd> 
<dt><b>–report</b> <i>arg</i></dt> 
<dd>Write supported partitions to file <i>arg</i>.</dd> 
<dt><b>–map-tree</b> <i>arg</i></dt> 
<dd>Write out the map tree to file <i>arg</i>.</dd> 
<dt><b>–consensus</b> <i>arg</i></dt> 
<dd>Write out consensus trees.</dd> 
<dt><b>–greedy-consensus</b> <i>arg</i></dt> 
<dd>Write out greedy consensus trees.</dd> 
<dt><b>–extended-consensus-L</b> <i>arg</i></dt> 
<dd>Write out extended consensus trees + lengths.</dd> 
<dt><b>–extended-consensus</b> <i>arg</i></dt> 
<dd>Write out extended consensus trees.</dd> 
<dt><b>–support-levels</b> <i>arg</i></dt> 
<dd>Write #branches versus LOD to file <i>arg</i>.</dd> 
<dt><b>–extended-support-levels</b> <i>arg</i></dt> 
<dd>Write #sub-branches versus LOD to file <i>arg</i>.</dd>
</dl> <h2>SEARCH OPTIONS:</h2>
<dl> 
<dt><b>–sub-partitions</b></dt> 
<dd>Search for partial splits.</dd> 
<dt><b>–depth</b> <i>arg</i> (=1)</dt> 
<dd>Depth at which to look for partial splits.</dd> 
<dt><b>–rooting</b> <i>arg</i> (=0.9)</dt> 
<dd>Threshold in search for partial splits.</dd> 
<dt><b>–odds-ratio</b> <i>arg</i> (=1.5)</dt> 
<dd>Report partial-splits only if removing taxa improves the odds by at least this ratio.</dd>
</dl> <h2>EXAMPLES:</h2>
<p>Compute the majority consensus tree, skipping the first 10% of trees:</p>
<dl> 
 
<dd> <pre>% trees-consensus newick.trees &gt; c50.tree
% trees-consensus newick.trees --skip=10% &gt; c50.tree
    </pre> </dd>
</dl>
<p>Skip the first 100 trees:</p>
<dl> 
 
<dd> <pre>% trees-consensus newick.trees --skip=100 &gt; c50.tree
    </pre> </dd>
</dl>
<p>Skip the first 20% of trees and take every 10th tree thereafter:</p>
<dl> 
 
<dd> <pre>% trees-consensus newick.trees --skip=20% -x10 &gt; c50.tree
    </pre> </dd>
</dl>
<p>Compute the 50% (majority) and 80% consensus trees:</p>
<dl> 
 
<dd> <pre>% trees-consensus newick.trees --consensus=0.5:c50.tree,0.8:c80.tree
% trees-consensus newick.trees --consensus=0.5,0.8:c80.tree &gt; c50.tree
    </pre> </dd>
</dl>
<p>Compute the MAP tree and write a summary of supported partitions:</p>
<dl> 
 
<dd> <pre>% trees-consensus --map-tree=MAP.tree --report=partitions.txt
    </pre> </dd>
</dl>
<p>Compute the MAP tree and write it to the standard output:</p>
<dl> 
 
<dd> <pre>% trees-consensus --map-tree=- --report=partitions.txt
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
