---
title: "genwqe_update(1)"
name: "genwqe_update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_update/"
description: "genwqe_update – IBM Hardware Accelerator Tool."
---

<p>genwqe_update – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_update [-h, --help] [-v,--verbose] [-C,--card &lt;cardno&gt;]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>[-V, <b>--version]</b> [-v, <b>--verbose]</b> [-f, <b>--file</b> &lt;image.rbf&gt;] [-p, <b>--partition</b> &lt;partition&gt;] Default: 1 [-x, <b>--verify</b> &lt;0:no|1:yes&gt;]</dd>
</dl>
<p>This utility updates the Genwqes FLASH with an new image from an *.rbf file. Do not disconnect the card from power while updating. Ensure you have the correct update image. Use of incorrect images or interrupting the update will make the card unusable. Example flashing a Genwqe default Partition (Partition 1):</p>
<dl> 
 
<dd>./genwqe_update <b>-C0</b> <b>-f</b> chip_a5_latest.rbf</dd>
</dl> <h3>Example flashing a Genwqe backup Partition (Partition 0):</h3>
<dl> 
 
<dd>./genwqe_update <b>-C0</b> <b>-p</b> 0 <b>-f</b> chip_a5_latest.rbf</dd>
</dl>
<p>Please note that updating the card can take some time. So please be patient and do not try to abort this process, because this might corrupt the card image, and the card won't work as expected afterwards.</p>
