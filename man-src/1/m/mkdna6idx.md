---
title: "mkdna6idx(1)"
name: "mkdna6idx"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdna6idx/"
description: "mkdna6idx – generate a six frame translation index"
---

<p>mkdna6idx – generate a six frame translation index</p> <h2>SYNOPSIS</h2>
<pre><code>mkdna6idx [options] &lt;indexname&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>mkdna6idx</b> is very similar to <b>mkvtree</b>. While <b>mkvtree</b> can handle sequences over arbitrary alphabets, <b>mkdna6idx</b> requires DNA-sequences as input. It generates two indices, namely:</p>

<p>•A flat index &quot;indexname&quot; for the the given DNA sequences. It mainly consists of the two files &quot;indexname.tis&quot; and &quot;indexname.ois&quot;. This index is mainly used for output purpose.</p>

<p>•An index &quot;indexname.6fr&quot; for the given DNA sequences translated in all six reading frames.This is used for computing the matches.</p>
<p>Please also see the Vmatch manual for a more detailed explanation of the usage.</p> <h2>OPTIONS</h2>
<p><b>-db</b> &lt;file&gt;</p>
<p>Specify database files (mandatory).</p>
<p><b>-smap</b> &lt;file&gt;</p>
<p>Specify file containing a symbol mapping. This describes the grouping of symbols. It is possible to set the environment variable MKVTREESMAPDIR to the path where these files can be found.</p>
<p><b>-transnum</b> &lt;table&gt;</p>
<p>Perform six frame translation. Specify codon translation table by a number in the range [1,23] except for 7, 8, 17, 18, 19 and 20; (default is 1):</p> <pre> 1 Standard
 2 Vertebrate Mitochondrial
 3 Yeast Mitochondrial
 4 Mold Mitochondrial; Protozoan Mitochondrial; Coelenterate Mitochondrial; Mycoplasma; Spiroplasma
 5 Invertebrate Mitochondrial
 6 Ciliate Nuclear; Dasycladacean Nuclear; Hexamita Nuclear
 9 Echinoderm Mitochondrial
10 Euplotid Nuclear
11 Bacterial
12 Alternative Yeast Nuclear
13 Ascidian Mitochondrial
14 Flatworm Mitochondrial
15 Blepharisma Macronuclear
16 Chlorophycean Mitochondrial
21 Trematode Mitochondrial
22 Scenedesmus Obliquus Mitochondrial
23 Thraustochytrium Mitochondrial</pre> <p><b>-indexname</b> &lt;string&gt;</p>
<p>Specify name for index to be generated.</p>
<p><b>-cpl</b></p>
<p>Use reverse complement of the input sequence.</p>
<p><b>-tis</b></p>
<p>Output transformed input sequences (tistab) to file.</p>
<p><b>-ois</b></p>
<p>Output original input sequences (oistab) to file.</p>
<p><b>-maxdepth</b> &lt;len&gt;</p>
<p>Restrict the sorting to prefixes of the given length.</p>
<p><b>-v</b></p>
<p>Verbose mode.</p>
<p><b>-version</b></p>
<p>Show the version of the Vmatch package</p>
<p><b>-help</b></p>
<p>Show help.</p> <h2>SEE ALSO</h2>
<p>mkvtree(1)</p>
