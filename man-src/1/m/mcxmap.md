---
title: "mcxmap(1)"
name: "mcxmap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxmap/"
description: "mcxmap – permute or remap the indices of graphs and matrices."
---

<p>mcxmap – permute or remap the indices of graphs and matrices.</p> <h2>SYNOPSIS</h2>
<pre><code>mcxmap -imx fname (input) [-o fname (output)] [-make-map (output map file name)] [-make-mapc (output map file name)] [-make-mapr (output map file name)] [-cmul a (coefficient)] [-cshift b (translate)] [-rmul c (coefficient)] [-rshift d (translate)] [-mul e (coefficient)] [-shift f (translate)] [-map fname (row/col map file)] [-rmap fname (row map file)] [-cmap fname (column map file)] [-mapi fname (row/col map file (use inverse))] [-rmapi fname (row map file (use inverse))] [-cmapi fname (column map file (use inverse))] [-tab fname (read (and map) tab file)]</code></pre><h2>DESCRIPTION</h2><p>This utility relabels graphs or matrices. Its main use is in applying a <i>map file</i> to a given matrix or graph. A map file contains a so called <i>map matrix</i> in mcl format that has some special properties (given further below). The functionality of mcxmap can also be provided by <b>mcx</b>, as a mapped matrix (i.e. the result of applying a map matrix to another matrix) is simply the usual matrix product of a matrix and a map matrix. However, <b>mcx</b> will construct a new matrix and leave the original matrix to be mapped alone. When dealing with huge matrices, considerable gains in efficiency memory-wise and time-wise can be achieved by doing the mapping in-place. This is what mcxmap does. In the future, its functionality may be embedded in <b>mcx</b> with new mcx operators.</p>
<p>The special properties of a map matrix are</p>
<p> <br/> <br/> • The column domain and row domain are of the same cardinality. <br/> <br/> <br/> <br/> • Each column has exactly one entry. <br/> <br/> <br/> <br/> • Each row domain index occurs in exactly one column. <br/>
</p>
<p>These properties imply that the matrix can be used as a map from the column domain onto the row domain. An example map matrix is found in the <b>EXAMPLES</b> Section.</p> <h2>OPTIONS</h2><p> <br/> <b>-o</b> fname (<i>output file</i>) <br/> Output file. <br/>
</p>
<p> <br/> <b>-imx</b> fname (<i>input file</i>) <br/> Input file. <br/>
</p>
<p> <br/> <b>-map</b> fname (<i>row/col map file)</i>) <br/> <br/> <br/> <b>-rmap</b> fname (<i>row map file</i>) <br/> <br/> <br/> <b>-cmap</b> fname (<i>column map file</i>) <br/> <br/> <br/> <b>-mapi</b> fname (<i>row/col map file (use inverse)</i>) <br/> <br/> <br/> <b>-rmapi</b> fname (<i>row map fil (use inverse)</i>) <br/> <br/> <br/> <b>-cmapi</b> fname (<i>column map fil (use inverse)</i>) <br/> <br/> <br/> Different ways to specify map files. <br/>
</p>
<p> <br/> <b>-make-map</b> (<i>output map file name</i>) <br/> <br/> <br/> <b>-make-mapc</b> (<i>output map file name</i>) <br/> <br/> <br/> <b>-make-mapr</b> (<i>output map file name</i>) <br/> <br/> <br/> Generate a map that maps the specified domain onto the appropriate canonical domain and write the map matrix to file. <br/>
</p>
<p> <br/> <b>-cmul</b> a (<i>coefficient</i>) <br/> <br/> <br/> <b>-cshift</b> b (<i>translate</i>) <br/> <br/> <br/> These options have affect if neither a column map file nor column canonification is specified. If any of the first two options is used, column indices i<i> are mapped to a*i+b</i>. <br/>
</p>
<p> <br/> <b>-rmul</b> c (<i>coefficient</i>) <br/> <br/> <br/> <b>-rshift</b> d (<i>translate</i>) <br/> <br/> <br/> These options have affect if neither a row map file nor row canonification is specified. If any of the first two options is used, indices i<i> are mapped to c*i+d</i>. <br/>
</p>
<p> <br/> <b>-mul</b> e (<i>coefficient</i>) <br/> <br/> <br/> <b>-shift</b> f (<i>translate</i>) <br/> <br/> <br/> If a map file is specified for a given domain, neither a map file nor canonification is specified. If any of the first two options is used, the indices i<i> will be mapped to e*i+f</i>. <br/>
</p>
<p> <br/> <b>-tab</b> fname (<i>read (and map) tab file</i>) <br/> This option requires the <b>-map</b> option. <b>mcxmap</b> will output the mapped tab definition. <br/>
</p> <h2>EXAMPLES</h2><p>The matrix below has two canonical domains which are identical. It denotes a map of the canonical domain onto itself, in which node 0 is relabeled to 8, node 1 is relabeled to 5, et cetera.</p>

<pre>(mclheader
mcltype matrix
dimensions 12x12
)
(mclmatrix
begin
0  8  $
1  5  $
2  3  $
3  2  $
4  4  $
5  6  $
6  7  $
7  9  $
8  1  $
9  10 $
10 11 $
11 0  $
)</pre>
 <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, <b>mcx(1)</b>, <b>mcxsubs(1)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
