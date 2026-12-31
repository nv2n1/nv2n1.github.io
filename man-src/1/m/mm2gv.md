---

title: "mm2gv(1)"
name: "mm2gv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mm2gv/"
description: "mm2gv – Matrix Market-DOT converters"
---

<p>mm2gv – Matrix Market-DOT converters</p> <h2>SYNOPSIS</h2>
<pre><code>mm2gv [ -cluv? ] [ -Ui ] [ -ooutfile ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>mm2gv</b> converts a sparse matrix of the Matrix Market format to a graph in the GV (formerly DOT) format. If the matrix <i>M</i> is not square, the graph is considered bipartite and the matrix is viewed as a bipartite graph adjacency matrix, with the rows and columns of the matrix specifying the two sets of vertices. Equivalently, the matrix is converted into a symmetric square matrix</p>
<table> <tr> <td style="text-align: center;">0</td> <td style="text-align: center;"><i>M</i></td> </tr> <tr> <td style="text-align: center;">$<i>M</i> sup <i>T</i>$</td> <td style="text-align: center;">0</td> </tr>
</table>
<p>a block matrix with square blocks of 0's in the upper left and lower right, the upper right block being <i>M</i> and the lower left block being the transpose of <i>M</i>. This matrix is then viewed as the adjacency matrix of the graph.</p>
<p>For a square matrix, <b>mm2gv</b> uses it directly as an adjacency matrix if its pattern of non-zero entries is symmetric; otherwise, it will treat it as a bipartite graph as with the case of non-square matrices. This behavior can be modified by the <b>-U</b> flag.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>This flag causes <b>mm2gv</b> to assign colors to the edges. The matrix element is scaled to the range [0,1] depending on where it lies between the minimum and maximum set matrix values. This scaled value is used as the <i>&quot;wt&quot;</i> attribute of the corresponding edge. In addition, this scalar value is mapped to an RGB value, which is stored as the edge <i>&quot;color&quot;</i>.</dd> 
<dt><b>-l</b></dt> 
<dd>If set, <b>mm2gv</b> attaches a label to the graph indicating the base name of the input file, and the number of nodes and edges.</dd> 
<dt><b>-u</b></dt> 
<dd>If specified, the graph is assumed to be undirected. By default, the graph generated is directed.</dd> 
<dt><b>-v</b></dt> 
<dd>This flag causes <b>mm2gv</b> to store the matrix values as the <i>&quot;len&quot;</i> attribute of the corresponding edge.</dd> 
<dt><b>-U</b><i>bflag</i></dt> 
<dd>Specifies how square matrices are handled. If <i>bflag</i> is 0, a square matrix will always be treated as an adjacency matrix. If <i>bflag</i> is 1 (the default), a square matrix with a symmetric pattern of non-zero entries will be used as an adjacency matrix; otherwise, it will be used a bipartite graph. If <i>bflag</i> is 2, a symmetric matrix will be used as an adjacency matrix; otherwise, it will be used a bipartite graph. If <i>bflag</i> is 3, any input matrix will be treated like a bipartite graph.</dd> 
<dt><b>-o</b><i>outfile</i></dt> 
<dd>Prints output to the file <i>outfile</i>. If not given, <b>mm2gv</b> uses stdout.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>Name of the file in MatrixMarket format. If no <i>file</i> operand is specified, the standard input will be used.</dd>
</dl> <h2>RETURN CODES</h2>
<p>Return <b>0</b> if there were no problems during conversion; and non-zero if any error occurred.</p> <h2>AUTHORS</h2>
<p>Yifan Hu &lt;yifanhu@yahoo.com&gt; <br/> Emden R. Gansner &lt;erg@graphviz.com&gt;</p> <h2>ADDITIONAL INFO</h2>
<p>See http://math.nist.gov/MatrixMarket/ for description of the format and http://www.cise.ufl.edu/research/sparse/matrices/ for a large collection of sparse matrices in this format.</p>
