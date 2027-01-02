---
title: "graphdump(1)"
name: "graphdump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-graphdump/"
description: "graphdump – build the compacted de Bruijn graph from many complete genomes"
---

<p>graphdump – build the compacted de Bruijn graph from many complete genomes</p> <h2>DESCRIPTION</h2>
<p>USAGE:</p>
<dl> 
<dt>graphdump</dt> 
<dd><b>-k</b> &lt;integer&gt; [-s &lt;&gt;] ... <b>-f</b> &lt;seq|group|dot|gfa1|gfa2|fasta&gt; [--prefix] [--] [--version] [-h] &lt;file name&gt;</dd>
</dl>
<p>Where:</p>
<p><b>-k</b> &lt;integer&gt;, <b>--kvalue</b> &lt;integer&gt;</p>
<dl> 
<dt>(required)</dt> 
<dd>Value of k</dd> 
<dt><b>-s</b> &lt;&gt;, <b>--seqfile</b> &lt;&gt;</dt> 
<dd>(accepted multiple times)</dd>
<dd>sequences file name</dd></dl>
<p><b>-f</b> &lt;seq|group|dot|gfa1|gfa2|fasta&gt;, <b>--format</b> &lt;seq|group|dot|gfa1|gfa2</p>
<dl> 
 
<dd>|fasta&gt;</dd>
</dl>
<dl> 
<dt>(required)</dt> 
<dd>Output format</dd>
</dl>
<p><b>--prefix</b></p>
<dl> 
 
<dd>Add a prefix to segments in GFA (in case if you have genomes with identical FASTA headers)</dd>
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
 
<dd>&lt;file name&gt;</dd>
</dl>
<dl> 
<dt>(required)</dt> 
<dd>input file name</dd>
<dd>This utility converts the binary output of TwoPaCo to another format</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andrius Merkys for the Debian distribution and <br/> can be used for any other usage of the program.</p>
