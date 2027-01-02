---
title: "twopaco(1)"
name: "twopaco"
section: "1"
letter: "t"
url: "/docs/linux/man/1-twopaco/"
description: "twopaco – build the compacted de Bruijn graph from many complete genomes"
---

<p>twopaco – build the compacted de Bruijn graph from many complete genomes</p> <h2>DESCRIPTION</h2>
<p>USAGE:</p>
<dl> 
<dt>twopaco</dt> 
<dd>{-f &lt;integer&gt;|--filtermemory &lt;float&gt;} [-o &lt;file name&gt;] [--test] [--tmpdir &lt;directory name&gt;] [-a &lt;integer&gt;] [-t &lt;integer&gt;] [-r &lt;integer&gt;] [-q &lt;integer&gt;] [-k &lt;oddc&gt;] [--] [--version] [-h] &lt;fasta files with genomes&gt; ...</dd>
</dl>
<p>Where:</p>
<p><b>-f</b> &lt;integer&gt;, <b>--filtersize</b> &lt;integer&gt;</p>
<dl> 
<dt>(OR required)</dt> 
<dd>Size of the filter</dd>
</dl>
<p><b>--</b> OR <b>--</b></p>
<p><b>--filtermemory</b> &lt;float&gt;</p>
<dl> 
<dt>(OR required)</dt> 
<dd>Memory in GBs allocated for the filter</dd>
</dl>
<p><b>-o</b> &lt;file name&gt;, <b>--outfile</b> &lt;file name&gt;</p>
<dl> 
 
<dd>Output file name prefix</dd>
</dl>
<p><b>--test</b></p>
<dl> 
 
<dd>Run tests</dd>
</dl>
<p><b>--tmpdir</b> &lt;directory name&gt;</p>
<dl> 
 
<dd>Temporary directory name</dd>
</dl>
<p><b>-a</b> &lt;integer&gt;, <b>--abundance</b> &lt;integer&gt;</p>
<dl> 
 
<dd>Vertex abundance threshold</dd>
</dl>
<p><b>-t</b> &lt;integer&gt;, <b>--threads</b> &lt;integer&gt;</p>
<dl> 
 
<dd>Number of worker threads</dd>
</dl>
<p><b>-r</b> &lt;integer&gt;, <b>--rounds</b> &lt;integer&gt;</p>
<dl> 
 
<dd>Number of computation rounds</dd>
</dl>
<p><b>-q</b> &lt;integer&gt;, <b>--hashfnumber</b> &lt;integer&gt;</p>
<dl> 
 
<dd>Number of hash functions</dd>
</dl>
<p><b>-k</b> &lt;oddc&gt;, <b>--kvalue</b> &lt;oddc&gt;</p>
<dl> 
 
<dd>Value of k</dd>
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
<dd>Program for construction of the condensed de Bruijn graph from complete genomes</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andrius Merkys for the Debian distribution and <br/> can be used for any other usage of the program.</p>
