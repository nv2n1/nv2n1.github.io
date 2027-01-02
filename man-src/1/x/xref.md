---
title: "xref(1)"
name: "xref"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xref/"
description: "xref"
---

<h3>Name</h3>
<p>xref|hvref - produce a cross reference list between H- and V-representations.</p>
 <h3>Synopsis</h3>
<p><b>xref</b> <i>[input-file]</i></p>
<p><b>hvref</b> <i>[input-file]</i></p> <h3>Description</h3>
<p>These programs are part of and must be compiled with <i>lrslib</i> which is a C library. All computations are done in exact arithmetic.</p>
<p><i>xref</i> and <i>hvref</i> produce a cross reference list between H- and V-representations.</p>
<p><b>xref/hvref</b> Cross reference listing between V- and H-representations</p>
<p>In the example below we start from an H-representation of cube.ine but the same steps apply to the V-representation cube.ext. It is recommended to first remove any redundancies from the input file using redund.</p>
<p>1. Add <b>printcobasis</b> and <b>incidence</b> options to cube.ine and run lrs. <br/> % cat cube.ine <br/> cube <br/> H-representation <br/> begin <br/> 6 4 rational <br/> 0 1 0 0 <br/> 0 0 1 0 <br/> 0 0 0 1 <br/> 1 -1 0 0 <br/> 1 0 -1 0 <br/> 1 0 0 -1 <br/> end <br/> printcobasis <br/> incidence</p>
<p>% lrs cube.ine cube.ext</p>
<p>2. Run xref on the output file cube.ext getting cube.ext.ex</p>
<p> <br/> % xref cube.ext <br/> % cat cube.ext.ex lg% cat cube.ext.x <br/> V-representation <br/> 1 4 5 6 # <br/> 2 1 5 6 # <br/> 3 2 4 6 # <br/> 4 1 2 6 # <br/> 5 3 4 5 # <br/> 6 1 3 5 # <br/> 7 2 3 4 # <br/> 8 1 2 3 #</p>

<p>3. Edit the file cube.ext.x to insert a second line that contains two integers</p>
<p>rows maxindex</p>
<p>where rows &gt;= # output lines in cube.ext.x <br/> maxindex &gt;= # input lines in cube.ine</p>
<p>or just use 0 0 and run hvref, the output will tell you which values to use.</p>
<p>% hvref cube.ext.x % hvref cube.ext.x</p>
<p> <br/> V-representation <br/> 8 8 <br/> 1: 4 5 6 <br/> 2: 1 5 6 <br/> 3: 2 4 6 <br/> 4: 1 2 6 <br/> 5: 3 4 5 <br/> 6: 1 3 5 <br/> 7: 2 3 4 <br/> 8: 1 2 3</p>
<p> <br/> H-representation <br/> 6 8 <br/> 1: 2 4 6 8 <br/> 2: 3 4 7 8 <br/> 3: 5 6 7 8 <br/> 4: 1 3 5 7 <br/> 5: 1 2 5 6 <br/> 6: 1 2 3 4 <br/> input rows=8 maxindex=6</p>

 <h3>Notes</h3>
<dl> 
<dt> 1.</dt> 
<dd>FAQ page</dd>
</dl>
<p>https://inf.ethz.ch/personal/fukudak/polyfaq/polyfaq.html</p>
<dl> 
<dt> 2.</dt> 
<dd>User's guide for lrslib</dd>
</dl>
<p>http://cgm.cs.mcgill.ca/~avis/C/lrslib/USERGUIDE.html</p> <h3>Author</h3>
<p>David Avis &lt;avis at cs dot mcgill dot ca &gt;</p> <h3>See also</h3>
<p><b>mplrs</b>(1), <b>lrslib</b>(5), <b>lrsnash</b>(1)</p>
