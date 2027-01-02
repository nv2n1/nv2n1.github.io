---
title: "TMscore(1)"
name: "tmscore"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmscore/"
description: "TM-score – an algorithm to calculate the similarity of topologies of two protein structures"
---

<p>TM-score – an algorithm to calculate the similarity of topologies of two protein structures</p> <h2>VERSION</h2>
<p>This documentation refers to TM-score version released on 2011/01/30</p> <h2>SYNOPSIS</h2>
<p>1. Run TM-score to compare 'model' and 'native':</p><pre><code>    TMscore model native</code></pre><p>2. Run TM-score with an assigned d0, e.g. 5 Angstroms:</p><pre><code>    TMscore model native -d 5</code></pre><p>3. Run TM-score with superposition output, e.g. 'TM.sup', and view in Rasmol:</p><pre><code>    TMscore model native -o TM.sup
    rasmol -script TM.sup</code></pre><h2>DESCRIPTION</h2>
<p>This program is to compare two protein structures and identify the best superposition that has the highest TM-score. Input structures must be in the PDB format. By default, TM-score is normalized by the second protein. Users can obtain a brief instruction by simply running the program without arguments.</p> <h2>OPTIONS</h2>
<p><b>-o</b> filename.sup Outputs the superposition to the specified file,
<br/> suitable for use in rasmol.</p><p><b>-d</b> value Sets d0 to the specified number of angstroms.</p> <h2>SEE ALSO</h2>
<p>TMalign, rasmol</p>
<p>When using this proram and for more detailed information, please refer to the publication in NucleicAcidsRes. (2005) Volume 33 page 2303ff. by Zhang and Skolnick.</p> <h2>AUTHOR</h2>
<p>For comments/suggestions,please contact email: zhng@umich.edu.</p>
<p>This manpage was compiled by Tim Booth (tbooth@ceh.ac.uk)</p>
