---
title: "graph2tree(1)"
name: "graph2tree"
section: "1"
letter: "g"
url: "/docs/linux/man/1-graph2tree/"
description: "graph2tree – insert the data of a scan graph file"
---

<p>graph2tree – insert the data of a scan graph file</p> <h2>SYNOPSIS</h2>
<pre><code>graph2tree [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>graph2tree</i></p>
<p>These options are available:</p>
<p><b>-i</b> &lt;InputFile.graph&gt; (required)</p>
<p><b>-o</b> &lt;OutputFile.bt&gt; (required)</p>
<p><b>-res</b> &lt;resolution&gt; (optional, default: 0.1 m)</p>
<p><b>-m</b> &lt;maxrange&gt; (optional)</p>
<p><b>-n</b> &lt;max scan no.&gt; (optional)</p>
<p><b>-log</b> (enable a detailed log file with statistics)</p>
<p><b>-compressML</b> (enable maximum-likelihood compression (lossy) after every scan)</p>
<p><b>-simple</b> (simple scan insertion ray by ray instead of optimized)</p>
<p><b>-clamping</b> &lt;p_min&gt; &lt;p_max&gt; (override default sensor model clamping probabilities between 0..1)</p>
<p><b>-sensor</b> &lt;p_miss&gt; &lt;p_hit&gt; (override default sensor model hit and miss probabilities between 0..1)</p>
<p>This tool is part of OctoMap and inserts the data of a scan graph file (point clouds with poses) into an octree. The output is a compact maximum-likelihood binary octree file (.bt, bonsai tree) and general octree files (.ot) with the full information.</p>
