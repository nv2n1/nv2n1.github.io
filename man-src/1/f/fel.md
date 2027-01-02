---
title: "fel(1)"
name: "fel"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fel/"
description: "fel"
---

<h3>Name</h3>
<p>fel - Project an H-representation or V-representation onto a subset of columns.</p> <h3>Synopsis</h3>
<p><b>fel</b> <i>[input-file] [output-file]</i></p>
<p><b>mpirun</b> -np [procs] <b>mplrs -fel</b> <i>[input-file] [output-file] [option...]</i></p> <h3>Description</h3>
<p><b>fel</b> is an alias of lrs which can also perform these functions via the <b>eliminate</b> and <b>project</b> options.</p>
<p><i>H-representation</i>. <br/> The input is projected onto a given set of columns using Fourier-Motzkin elimination. An H-representation is output after each iteration. <b>mplrs -fel</b> is a fully parallel version that performs one iteration only, see <b>mplrs(1)</b>. <br/> <i>V-representation</i>. <br/> The specified columns are extracted and redundant rows are removed. The output can be can be piped directly into <b>lrs</b>. Not implemented in <b>mplrs</b>.</p>
 <h3>Options</h3>
<p>These options are placed <b>after</b> the end statement.</p>
<p><b>eliminate k i_1 i_2 ... i_k </b> (new in v7.2) <br/> <i>(H-representation)</i> Eliminates k variables in an H-representation corresponding to cols i_1 .. i_k by projection onto the remaining variables using the Fourier-Motzkin method. Variables are eliminated in the order given and redundancy is removed after each iteration. <br/> <i>(V-representation)</i> Delete the k given columns from the input matrix and remove redundancies (cf. <b>extract</b> where redundancies are not removed). <br/> Column indices are between 1 and n-1 and column zero cannot be eliminated. The output is a valid lrs input file.</p>

<p><b>project k i_1 i_2 ... i_k </b> (new in v7.2) <br/> <i>(H-representation)</i> Project the polyhedron onto the k variables corresponding to cols i_1 .. i_k using the Fourier-Motzkin method. Column indices are between 1 and n-1 and column zero is automatically retained. Variables not contained in the list are eliminated using a heuristic which chooses the column which minimizes the product of the number of positive and negative entries. Redundancy is removed after each iteration using linear programming. <br/> <i>(V-representation)</i> Extract the k given columns from the input matrix and remove redundancies. Column indices are between 1 and n-1 and column zero is automatically extracted (cf. <b>extract</b> where redundancies are not removed). <br/> The output as a valid lrs input file.</p>
<p>See also <b>extract</b> in <b><a href="/docs/linux/man/1-lrs/">lrs</a>(1)</b>.</p>
<p><b>verbose</b></p>
<p>For an H-representation give, for each iteration, statistics on how many new inequaties were created and how many of these were redundant. See <b>Example</b> below.</p>
 <h3>Example</h3>
<p>(1) Project onto columns 1 and 3 in an H-representation</p>
<p> <br/> % cat cube.ine <br/> cube.ine <br/> H-representation <br/> begin <br/> 6 4 rational <br/> 1 1 0 0 <br/> 1 0 1 0 <br/> 1 0 0 1 <br/> 1 -1 0 0 <br/> 1 0 0 -1 <br/> 1 0 -1 0 <br/> end <br/> project 2 1 3 <br/> verbose</p>
<p> <br/> % fel cube.ine <br/> fel:lrslib_v.7.3_2024.1.10(64bit,lrslong.h,hybrid_arithmetic) <br/> *Input taken from cube.ine <br/> cube</p>
<p> <br/> *switching to fel mode <br/> *project 2 1 3 <br/> *after removing column 2 <br/> *checking for redundant rows only <br/> H-representation <br/> begin <br/> 4 3 rational <br/> 0 1 0 <br/> 1 -1 0 <br/> 1 0 -1 <br/> -1 0 1 <br/> end <br/> *number of number after number of remaining column <br/> *inequalties removing col redundancies rows removed <br/> * 7 6 2 4 2 <br/> --------------------------------------------------------------------</p>

<p> <br/> *original vars remaining: 1 3</p>
<p>(2) Eliminate columns 1,2,3 from a V-representation</p>
<p> <br/> % cat cp4.ext <br/> V-representation <br/> begin <br/> 8 7 rational <br/> 1 0 0 0 0 0 0 <br/> 1 0 1 1 1 1 0 <br/> 1 1 1 0 0 1 1 <br/> 1 1 0 0 1 1 0 <br/> 1 0 0 1 0 1 1 <br/> 1 1 1 1 0 0 0 <br/> 1 0 1 0 1 0 1 <br/> 1 1 0 1 1 0 1 <br/> end <br/> eliminate 3 1 2 3</p>
<p> <br/> % lrs cp4.ext <br/> lrs:lrslib_v.7.3_2024.1.12(64bit,lrslong.h,hybrid_arithmetic) <br/> *Input taken from cp4.ext <br/> cp4</p>
<p> <br/> *switching to fel mode <br/> *eliminate 3 1 2 3 <br/> *checking for redundant rows only <br/> V-representation <br/> begin <br/> 4 4 rational <br/> 1 1 1 0 <br/> 1 0 1 1 <br/> 1 0 0 0 <br/> 1 1 0 1 <br/> end <br/> *columns retained: 0 4 5 6</p>
 <h3>Notes</h3>
<dl> 
<dt> 1.</dt> 
<dd>FAQ page</dd>
</dl>
<p>https://inf.ethz.ch/personal/fukudak/polyfaq/polyfaq.html</p>
<dl> 
<dt>2.</dt> 
<dd>User's guide for lrslib</dd>
</dl>
<p>http://cgm.cs.mcgill.ca/%7Eavis/C/lrslib/USERGUIDE.html</p> <h3>Author</h3>
<p>David Avis &lt;avis at cs dot mcgill dot ca &gt;</p> <h3>See also</h3>
<p><b><a href="/docs/linux/man/1-lrs/">lrs</a></b>(1), <b>mplrs</b>(1), <b>lrslib</b>(5),</p>
