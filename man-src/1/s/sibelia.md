---
title: "Sibelia(1)"
name: "sibelia"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sibelia/"
description: "Sibelia – comparative genomics tool"
---

<p>Sibelia – comparative genomics tool</p> <h2>DESCRIPTION</h2>
<p>USAGE:</p>
<dl> 
<dt>Sibelia</dt> 
<dd>{-s &lt;loose|fine|far&gt;|-k &lt;file name&gt;} [-o &lt;dir name&gt;] [--noblocks] [-r] [-a] [-m &lt;integer&gt;] [-q] [-g] [-v] [-t &lt;dir name&gt;] [--lastk &lt;integer &gt; 1&gt;] [--allstages] [--gff] [--nopostprocess] [--correctboundaries] [-i &lt;integer &gt; 0&gt;] [--] [--version] [-h] &lt;fasta files with genomes&gt; ...</dd>
</dl>
<p>Where:</p>
<p><b>-s</b> &lt;loose|fine|far&gt;, <b>--parameters</b> &lt;loose|fine|far&gt;</p>
<dl> 
<dt>(OR required)</dt> 
<dd>Parameters set, used for the simplification. Option</dd>
<dd>&quot;loose&quot; produces fewer blocks, but they are larger (&quot;fine&quot; is opposite).</dd></dl>
<p><b>--</b> OR <b>--</b></p>
<p><b>-k</b> &lt;file name&gt;, <b>--stagefile</b> &lt;file name&gt;</p>
<dl> 
<dt>(OR required)</dt> 
<dd>File that contains manually chosen simplifications</dd>
<dd>parameters. See USAGE file for more information.</dd></dl>
<p><b>-o</b> &lt;dir name&gt;, <b>--outdir</b> &lt;dir name&gt;</p>
<dl> 
 
<dd>Directory where output files are written</dd>
</dl>
<p><b>--noblocks</b></p>
<dl> 
 
<dd>Do not compute synteny blocks</dd>
</dl>
<p><b>-r</b>, <b>--inram</b></p>
<dl> 
 
<dd>Perform all computations in RAM, don't create temp files.</dd>
</dl>
<p><b>-a</b>, <b>--sharedonly</b></p>
<dl> 
 
<dd>Output only blocks that occur exactly once in each input sequence.</dd>
</dl>
<p><b>-m</b> &lt;integer&gt;, <b>--minblocksize</b> &lt;integer&gt;</p>
<dl> 
 
<dd>Minimum size of a synteny block, default value = 5000 BP.</dd>
</dl>
<p><b>-q</b>, <b>--sequencesfile</b></p>
<dl> 
 
<dd>Output sequences of synteny blocks (FASTA format).</dd>
</dl>
<p><b>-g</b>, <b>--graphfile</b></p>
<dl> 
 
<dd>Output resulting condensed de Bruijn graph (in dot format).</dd>
</dl>
<p><b>-v</b>, <b>--visualize</b></p>
<dl> 
 
<dd>Draw circos diagram with blocks at different stages.</dd>
</dl>
<p><b>-t</b> &lt;dir name&gt;, <b>--tempdir</b> &lt;dir name&gt;</p>
<dl> 
 
<dd>Directory where temporary files are stored.</dd>
</dl>
<p><b>--lastk</b> &lt;integer &gt; 1&gt;</p>
<dl> 
 
<dd>Value of K used for the synteny blocks inferring.</dd>
</dl>
<p><b>--allstages</b></p>
<dl> 
 
<dd>Output coordinates of synteny blocks from all stages</dd>
</dl>
<p><b>--gff</b></p>
<dl> 
 
<dd>Use GFF format for reporting blocks coordinates</dd>
</dl>
<p><b>--nopostprocess</b></p>
<dl> 
 
<dd>Do not perform postprocessing (stripe gluing).</dd>
</dl>
<p><b>--correctboundaries</b></p>
<dl> 
 
<dd>Correct boundaries of unique synteny blocks.</dd>
</dl>
<p><b>-i</b> &lt;integer &gt; 0&gt;, <b>--maxiterations</b> &lt;integer &gt; 0&gt;</p>
<dl> 
 
<dd>Maximum number of iterations during a stage of simplification, default = 4.</dd>
</dl>
<p><b>--</b>, <b>--ignore_rest</b></p>
<dl> 
 
<dd>Ignores the rest of the labeled arguments following this flag.</dd>
</dl>
<p><b>--version</b></p>
<dl> 
 
<dd>Displays version information and exits.</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Displays usage information and exits.</dd>
</dl>
<dl> 
<dt>&lt;fasta files with genomes&gt;</dt> 
<dd>(accepted multiple times)</dd> 
<dt>(required)</dt> 
<dd>FASTA file(s) with nucleotide sequences.</dd>
<dd>Program for finding syteny blocks in closely related genomes</dd></dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
