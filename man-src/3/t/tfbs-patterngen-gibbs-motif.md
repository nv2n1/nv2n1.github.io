---
title: "TFBS::PatternGen::Gibbs::Motif(3)"
name: "tfbs-patterngen-gibbs-motif"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tfbs-patterngen-gibbs-motif/"
description: "TFBS::PatternGen::Gibbs::Motif – class for unprocessed motifs and associated numerical scores created by the Gibbs program"
---

<p>TFBS::PatternGen::Gibbs::Motif – class for unprocessed motifs and associated numerical scores created by the Gibbs program</p>  <h2>DESCRIPTION</h2>
<p>TFBS::PatternGen::Gibbs::Motif is used to store and manipulate unprocessed motifs and associated numerical scores created by the Gibbs program. You do not normally want to create a TFBS::PatternGen::Gibbs::Motif yourself. They are created by running TFBS::PatternGen::Gibbs</p> <h2>FEEDBACK</h2>
<p>Please send bug reports and other comments to the author.</p> <h2>AUTHOR - Boris Lenhard and Wynand Alkema</h2>
<p>Boris Lenhard &lt;Boris.Lenhard@cgb.ki.se&gt; Wynand Alkema &lt;Wynand.Alkema@cgb.ki.se&gt;</p> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are preceded with an underscore.</p> <h3>MAP</h3>
<pre> Title   : MAP
 Usage   : my $map_score = $motif-&gt;MAP;
 Function: returns MAP score for the detected motif
           (This is a backward compatibility method. For consistency,
            you should use $motif-&gt;tag('MAP_score') instead
 Returns : float (a scalar)
 Args    : none
</pre> <h3>Other methods</h3>
<p>TFBS::PatterGen::Motif::Gibbs inherits from TFBS::PatternGen::Motif, which inherits from TFBS::Matrix. Please consult the documentation of those modules for additional available methods.</p>
