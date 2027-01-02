---
title: "ncoils(1)"
name: "ncoils"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncoils/"
description: "ncoils – prediction of coiled-coil secondary structure elements"
---

<p>ncoils – prediction of coiled-coil secondary structure elements</p> <h2>SYNOPSIS</h2>
<p>ncoils [OPTION] &lt; [FASTA FILE]</p><p>ncoils -f &lt; /usr/share/doc/ncoils/1srya.fa</p><h2>DESCRIPTION</h2>
<p>ncoils is a program that compares a sequence to a database of known parallel two-stranded coiled-coils and derives a similarity score. By comparing this score to the distribution of scores in globular and coiled-coil proteins, the program then calculates the probability that the sequence will adopt a coiled-coil conformation.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f, -fasta</dt> 
<dd>fasta output - coils as 'x', like '-x' in seg</dd> 
<dt>-c</dt> 
<dd>concise mode - which sequences have any coils (and how many)</dd> 
<dt>-min_seg &lt;int&gt;</dt> 
<dd>for concise mode - only report sequence if &gt;= min coil segments</dd> 
<dt>-min_P &lt;float&gt;</dt> 
<dd>minimum P to define coil segment; DEFAULT = 0.5</dd> 
<dt>-win &lt;int&gt;</dt> 
<dd>window size; DEFAULT = 21</dd> 
<dt>-w</dt> 
<dd>weight heptad positions a&amp;d the same as b,c,e,f,g</dd> 
<dt>-v</dt> 
<dd>verbose/debug mode - print extra junk</dd>
</dl> <h2>EXAMPLES</h2>
<p>&quot;coils-wrap -m MTIDK -i /usr/share/doc/ncoils/1srya.fa -o /tmp/coils.out -r /tmp/coils_raw.txt &amp;&amp; less /tmp/coils.out /tmp/coils_raw.txt&quot;</p>
<p>&quot;ncoils -win 14 &lt; /usr/share/doc/ncoils/1srya.fa&quot;</p> <h2>ENVIRONMENT</h2>
<p>COILSDIR - specifies the directory containing the file new.mat overriding the default <i>/usr/share/ncoils</i></p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/ncoils/*.mat</i></dt> 
<dd>matrix data files</dd>
</dl> <h2>AUTHOR</h2>
<p>R.B. Russell, A.N. Lupas</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>GPL</p>
<p>Based on Lupas, Van Dyck &amp; Stock (1991) Science 252,1162-1164</p> <h2>SEE ALSO</h2>
<p><b>coils-wrap</b>(1), &quot;usr/share/doc/coils/README&quot;, &lt;http://www.russelllab.org/cgi-bin/coils/coils-svr.pl&gt;</p>
<dl> 
<dt>A Lupas: Prediction and Analysis of Coiled-Coil Structures. Methods in Enzymology, 266, 513-525, 1996</dt> 
 
<dt>A. Lupas, M. Van Dyke, and J. Stock: Predicting coiled coils from protein sequences. Science, 252, 1162-1164, 1991</dt> 

</dl>
