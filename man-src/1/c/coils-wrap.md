---
title: "coils-wrap(1)"
name: "coils-wrap"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coils-wrap/"
description: "coils-wrap – runs ncoils three times to give you a three-window output"
---

<p>coils-wrap – runs ncoils three times to give you a three-window output</p> <h2>SYNOPSIS</h2>
<pre><code>coils-wrap [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>coils-wrap runs ncoils three times to give you a three-window output.</p>
<p>ncoils is a program that compares a sequence to a database of known parallel two-stranded coiled-coils and derives a similarity score. By comparing this score to the distribution of scores in globular and coiled-coil proteins, the program then calculates the probability that the sequence will adopt a coiled-coil conformation.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-i</dt> 
<dd>input file in FASTA format</dd> 
<dt>-o</dt> 
<dd>output file</dd> 
<dt>-r</dt> 
<dd>raw output file, default: `&lt;output file&gt;_raw'</dd> 
<dt>-m</dt> 
<dd>matrix type; set matrix (MTK or MTIDK)</dd> 
<dt>-w</dt> 
<dd>weight a&amp;d = b,c,e,f&amp;g (boolean)</dd>
</dl> <h2>EXAMPLES</h2>
<p>&quot;coils-wrap -m MTIDK -i /usr/share/doc/ncoils/1srya.fa -o /tmp/coils.out -r /tmp/coils_raw.txt &amp;&amp; less /tmp/coils.out /tmp/coils_raw.txt&quot;</p>
<p>&quot;ncoils -win 14 &lt; /usr/share/doc/ncoils/1srya.fa&quot;</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/coiledcoils/*.mat</i></dt> 
<dd>matrix data files</dd>
</dl> <h2>AUTHOR</h2>
<p>R.B. Russell, A.N. Lupas, 1999</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>GPL</p>
<p>Based on Lupas, Van Dyck &amp; Stock (1991) Science 252,1162-1164</p> <h2>SEE ALSO</h2>
<p><b>ncoils</b>(1), &quot;usr/share/doc/coils/README&quot;, &lt;http://www.russelllab.org/cgi-bin/coils/coils-svr.pl&gt;</p>
<dl> 
<dt>A Lupas: Prediction and Analysis of Coiled-Coil Structures. Methods in Enzymology, 266, 513-525, 1996</dt> 
 
<dt>A. Lupas, M. Van Dyke, and J. Stock: Predicting coiled coils from protein sequences. Science, 252, 1162-1164, 1991</dt> 

</dl>
