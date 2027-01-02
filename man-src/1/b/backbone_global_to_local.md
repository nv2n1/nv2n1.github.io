---
title: "backbone_global_to_local(1)"
name: "backbone_global_to_local"
section: "1"
letter: "b"
url: "/docs/linux/man/1-backbone_global_to_local/"
description: "addUnalignedIntervals – part of mauveAligner package alignmentProjector – part of mauveAligner package backbone_global_to_local - part of mauveAligner package bbAnalyze - part of mauveAligner package..."
---

<p>addUnalignedIntervals – part of mauveAligner package <br/> alignmentProjector - part of mauveAligner package <br/> backbone_global_to_local - part of mauveAligner package <br/> bbAnalyze - part of mauveAligner package <br/> createBackboneMFA - part of mauveAligner package <br/> getAlignmentWindows - part of mauveAligner package <br/> getOrthologList - part of mauveAligner package <br/> makeBadgerMatrix - part of mauveAligner package <br/> mauveToXMFA - part of mauveAligner package <br/> mfa2xmfa - part of mauveAligner package <br/> projectAndStrip - part of mauveAligner package <br/> randomGeneSample - part of mauveAligner package <br/> scoreAlignment - part of mauveAligner package <br/> stripGapColumns - part of mauveAligner package <br/> stripSubsetLCBs - part of mauveAligner package <br/> toGrimmFormat - part of mauveAligner package <br/> toMultiFastA - part of mauveAligner package <br/> toRawSequence - part of mauveAligner package <br/> uniqueMerCount - part of mauveAligner package <br/> uniquifyTrees - part of mauveAligner package <br/> xmfa2maf - part of mauveAligner package</p> <h2>DESCRIPTION</h2>
<p>These tools belong to the mauveAligner package. They are not explicitly documented but are printing a synopsis line which is repeated here.</p>
<p><b>addUnalignedIntervals</b> <i>&lt;input interval file&gt; &lt;output interval file&gt;</i></p>
<p><b>alignmentProjector</b> <i>&lt;input xmfa&gt; &lt;output xmfa&gt; &lt;mfa seq input&gt; &lt;mfa seq output&gt; &lt;list of seqs to include, starting at 0&gt;</i></p>
<p><b>backbone_global_to_local</b> <i>&lt;xmfa file&gt; &lt;backbone file&gt; &lt;output file&gt;</i></p>
<p><b>bbAnalyze</b> <i>&lt;xmfa file&gt; &lt;guide tree&gt; &lt;backbone seqpos file&gt; &lt;backbone col file&gt; &lt;annotated seq index&gt; &lt;output file&gt;</i></p>
<dl> 
 
<dd>annotated seq index starts at 0.</dd>
</dl>
<p><b>createBackboneMFA</b> <i>&lt;input interval file&gt; &lt;output MFA name&gt;</i></p>
<p><b>getAlignmentWindows</b> <i>&lt;XMFA alignment&gt; &lt;window length&gt; &lt;window shift amount&gt; &lt;base output filename&gt;</i></p>
<p><b>getOrthologList</b> <i>getOrthologList &lt;input xmfa&gt; &lt;backbone seq file&gt; &lt;reference genome&gt; &lt;CDS ortholog filename&gt; &lt;CDS alignment base name&gt;</i></p>
<p><b>makeBadgerMatrix</b> <i>makeBadgerMatrix &lt;input xmfa&gt; &lt;output badger file&gt; &lt;LCB coordinate file&gt;</i></p>
<p><b>mauveToXMFA</b> <i>mauveToXMFA &lt;Mauve Alignment input&gt; &lt;XMFA output&gt;</i></p>
<p><b>mfa2xmfa</b> <i>&lt;MFA alignment input&gt; &lt;XMFA alignment output&gt; [Unaligned FastA output]</i></p>
<p><b>projectAndStrip</b> <i>&lt;input xmfa&gt; &lt;output xmfa&gt; &lt;seq1&gt; &lt;seq2&gt;...&lt;seqN&gt;</i></p>
<dl> 
 
<dd>Numeric sequence identifiers start at 0.</dd>
</dl>
<p><b>randomGeneSample</b> <i>&lt;input xmfa&gt; &lt;backbone seq file&gt; &lt;sample genome&gt; &lt;number of genes&gt; &lt;output base name&gt; [random seed]</i></p>
<p><b>scoreAlignment</b> <i>&lt;correct alignment&gt; &lt;calculated alignment&gt; [evolved sequence file] [slagan]</i></p>
<p><b>stripGapColumns</b> <i>&lt;input XMFA&gt; &lt;output XMFA&gt;</i></p>
<p><b>stripSubsetLCBs</b> <i>&lt;input xmfa&gt; &lt;input bbcols&gt; &lt;output xmfa&gt; [min LCB size] [min genomes] [randomly subsample to X kb]</i></p>
<p><b>toGrimmFormat</b> <i>&lt;Mauve Alignment&gt; &lt;genome 1 chr lengths&gt;...&lt;genome N chr lengths&gt;</i></p>
<p><b>toMultiFastA</b> <i>&lt;input interval file&gt; &lt;output base name&gt;</i></p>
<p><b>toRawSequence</b> <i>&lt;input sequence&gt; &lt;output file&gt;</i></p>
<p><b>uniqueMerCount</b> <i>&lt;Sorted Mer List&gt;</i></p>
<p><b>uniquifyTrees</b> <i>&lt;nexus input file&gt; &lt;nexus output file&gt;</i></p>
<dl> 
 
<dd>All trees in the input file must have the same number of taxa and the same taxon labels</dd>
</dl>
<p><b>xmfa2maf</b> <i>&lt;xmfa input&gt; &lt;maf output&gt;</i></p>
