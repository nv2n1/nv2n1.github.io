---
title: "mcxdump(1)"
name: "mcxdump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxdump/"
description: "mcxdump – dump matrices, optionally map indices to labels"
---

<p>mcxdump – dump matrices, optionally map indices to labels</p> <h2>SYNOPSIS</h2>
<pre><code>mcxdump [-imx &lt;fname&gt; (matrix file)] [-icl &lt;fname&gt; (cluster file to be dumped line-wise)] [-tf &lt;spec&gt; (apply unary transformations to input matrix)] [-imx-cat &lt;fname&gt; (concatenation matrix file)] [-imx-tree &lt;fname&gt; (concatenation cone file)] [--skeleton (read empty matrix, honour domains)] [-o &lt;fname&gt; (output file name ('-' for stdout))] [-digits &lt;num&gt; (output precision)] [-tab &lt;fname&gt; (row/column tab (label) file)] [-tabc &lt;fname&gt; (column tab file)] [-tabr &lt;fname&gt; (row tab file)] [--lazy-tab (allow tab/domain mismatch)] [--transpose (work with the transpose)] [--no-values (omit values)] [--omit-empty (omit empty columns)] [--no-loops (omit loops)] [--force-loops (force loops)] [--dump-pairs (emit pairs per line)] [--dump-table (dump table format)] [-dump-sif &lt;tag&gt; (dump sif format)] [-dump-sifx &lt;tag&gt; (dump extended sif format with weights)] [--dump-lines (emit rows per line)] [--dump-rlines (omit leading identifier)] [--dump-vlines (add leading identifier values)] [--dump-lead-off (omit leading identifier)] [--dump-lower (dump lower part excluding diagonal)] [--dump-loweri (dump lower part including diagonal)] [--dump-upper (dump upper part excluding diagonal)] [--dump-upperi (dump upper part including diagonal)] [--write-tabc (dump tab file on column domain)] [--write-tabr (dump tab file on row domain)] [--dump-domc (dump column domain)] [--dump-domr (dump row domain)] [-table-nfields &lt;num&gt; (output first &lt;num&gt; fields)] [-table-nlines &lt;num&gt; (output first &lt;num&gt; lines)] [--newick (output newick format)] [-newick [NBI]+ (exclude Number|Branch-length|Indent)] [--write-matrix ((deconcatenate) write matrices)] [-split-stem &lt;str&gt; ((deconcatenate) matrices file name stem)] [-cat-max &lt;num&gt; ((deconcatenate) write first &lt;num&gt; matrices)] [-sep-value &lt;str&gt; (node/value separator)] [-sep-field &lt;str&gt; (field separator)] [-sep-lead &lt;str&gt; (lead separator)] [-sep-cat &lt;str&gt; (concatenation separator)] [-prefixc &lt;str&gt; (prefix column indices with &lt;str&gt;)] [-sort size-{ascending,descending} (vector sort mode)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)]</code></pre><h2>DESCRIPTION</h2><p><b>mcxdump</b> reads a data file satisfying the mcl input format (refer to <b>mcxio(5)</b>). It outputs a line-based format. The <b>--dump-pairs</b> option yields a single matrix entry per line, identified by the respective column and row identifiers (either index or label) separated by the field separator. The <b>--dump-lines</b> and <b>--dump-rlines</b> result in the joining of all row entries on a single line, separated by the field separator. For both formats, the matrix value corresponding with a particular entry is by default output as well.</p>
<p><b>mcxdump</b> can also act on files that contain concatenated matrices. Refer to the group of options headed by <b>-imx-cat</b> <i>fname</i>.</p> <h2>OPTIONS</h2><p> <br/> <b>-imx</b> &lt;fname&gt; (<i>matrix file</i>) <br/> Input matrix. <br/>
</p>
<p> <br/> <b>-icl</b> &lt;fname&gt; (<i>cluster file</i>) <br/> This specifies the input matrix, and sets up a cluster-wise line-based label dump. This option is fully equivalent to the combination of <b>--dump-rlines</b> and <b>--no-values</b>. <br/>
</p>
<p> <br/> <b>-tf</b> &lt;spec&gt; (<i>apply unary transformations to input matrix</i>) <br/> Applies the specified transformation to the matrix before it is output. Refer to <b>mcxio(5)</b> for a description of the transformation syntax. <br/>
</p>
<p> <br/> <b>--transpose</b> (<i>work with the transpose</i>) <br/> Work with the tranpsose of the input matrix. <br/>
</p>
<p> <br/> <b>--skeleton</b> (<i>read empty matrix, honour domains</i>) <br/> No entries are read, only domains. <br/>
</p>
<p> <br/> <b>-o</b> &lt;fname&gt; (<i>output file name</i>) <br/> Output stream. Use -<i> for STDOUT.</i> <br/>
</p>
<p> <br/> <b>-digits</b> &lt;num&gt; (<i>output precision</i>) <br/> Specify the precision to use in native interchange format. <br/>
</p>
<p> <br/> <b>-tab</b> &lt;fname&gt; (<i>row/column tab (label) file</i>) <br/> Substitute column indices and row indices by labels from the tab file. Since the same tab file is used for both, this implies that the matrix domains are identical. <br/>
</p>
<p> <br/> <b>-tabc</b> &lt;fname&gt; (<i>column tab file</i>) <br/> Substitute column indices by labels from the tab file. <br/>
</p>
<p> <br/> <b>-tabr</b> &lt;fname&gt; (<i>row tab file</i>) <br/> Substitute row indices by labels from the tab file. <br/>
</p>
<p> <br/> <b>--lazy-tab</b> (<i>allow tab/domain mismatch</i>) <br/> If used, the tab file domain(s) do not necessarily need to match the corresponding domain in the input matrix. Entries missing in the tab files will be replaced by a question mark. <br/>
</p>
<p> <br/> <b>--no-values</b> (<i>omit values</i>) <br/> Do not emit values. <br/>
</p>
<p> <br/> <b>--omit-empty</b> (<i>omit empty columns</i>) <br/> Do not output line data (with <b>--dump-table</b> or <b>--dump-lines</b> or related options) for those columns that are empty. <br/>
</p>
<p> <br/> <b>--no-loops</b> (<i>omit loops</i>) <br/> Do not output entries for which the row index equals the column index, if present. Applies only to matrices for which column and row domains are equal. <br/>
</p>
<p> <br/> <b>--force-loops</b> (<i>force loops</i>) <br/> For each column, force output of a row entry that matches the column index. Applies only to matrices for which column and row domains are equal. <br/>
</p>
<p> <br/> <b>--dump-pairs</b> (<i>emit pairs per line</i>) <br/> <br/> <br/> <b>-dump-sif</b> &lt;tag&gt; (<i>dump sif format</i>) <br/> <br/> <br/> <b>-dump-sifx</b> &lt;tag&gt; (<i>dump extended sif format with weights</i>) <br/> <br/> <br/> <b>--dump-lines</b> (<i>emit rows per line</i>) <br/> <br/> <br/> <b>--dump-rlines</b> (<i>omit leading column node</i>) <br/> <br/> <br/> <b>--dump-vlines</b> (<i>add leading column values</i>) <br/> <br/> <br/> <b>--dump-lead-off</b> (<i>do not dump leading identifiers</i>) <br/> <br/> <br/> <b>--dump-lower</b> (<i>dump lower part excluding diagonal</i>) <br/> <br/> <br/> <b>--dump-loweri</b> (<i>dump lower part including diagonal</i>) <br/> <br/> <br/> <b>--dump-upper</b> (<i>dump upper part excluding diagonal</i>) <br/> <br/> <br/> <b>--dump-upperi</b> (<i>dump upper part including diagonal</i>) <br/> <br/> <br/> <b>--dump-pairs</b> is the default mode of output. Each matrix entry is output as a single pair of column-identifier and row-identifier per line, optionally followed by the value of the corresponding matrix entry. All fields are separated by the field separator.</p>
<p>Use <b>-dump-sif</b> <i>&lt;tag&gt;</i> to dump SIF format. The argument <i>&lt;tag&gt;</i> will be used as the edge type (the second column in SIF format). The option <b>-dump-sifx</b> <i>&lt;tag&gt;</i> is similar except that an extended format is produced where the label is followed by the colon character and the edge weight.</p>
<p>With <b>--dump-lines</b>, each matrix column is output on a single line, with row identifiers separated by the field separator and values attached to the row identifier by the node/value separator. In this format, the column identifier is output as the leading field.</p>
<p><b>--dump-rlines</b> is as <b>--dump-lines</b>, except that the column identifier is not output. Use <b>--dump-lead-off</b> to preclude the output of the leading identifiers (for line-based outputs).</p>
<p><b>--dump-vlines</b> is as <b>--dump-lines</b>. The leading identifiers are followed by a value associated with the entire column. This can be used to dump the output given by <b>clm vol</b>. The value provided is a measure for the stability of the cluster that follows.</p>
<p>The options pertaining to <i>lower</i> and <i>upper</i> dumps currently only work with <b>--dump-pairs</b>. They act to only output the specified part of the matrix. <br/>
</p>
<p> <br/> <b>--dump-table</b> (<i>dump table format</i>) <br/> <br/> <br/> <b>-table-nfields</b> (<i>field limit</i>) <br/> <br/> <br/> <b>-table-nlines</b> (<i>line/row limit</i>) <br/> <br/> <br/> Output table format. In table format no indices are printed by default and all values are printed including zeroes. The options <b>-table-nfields</b> and <b>-table-nlines</b> can be used to limit the number of fields and lines to be printed. Note that fields correspond to MCL matrix rows and that lines correspond to MCL matrix columns, as MCL calls its primary indices column indices. Use <b>--dump-lead-off</b> to preclude the output of the leading identifiers (for line-based outputs). <br/>
</p>
<p> <br/> <b>--newick</b> (<i>output newick format</i>) <br/> <br/> <br/> <b>-newick</b> [NBI]+ (<i>newick, exclude Number|Branch-length|Indent</i>) <br/> <br/> <br/> Output a hierarchical clustering specified by <b>-imx-tree</b> in Newick tree format. <br/>
</p>
<p> <br/> <b>--write-tabc</b> (<i>dump tab file on column domain</i>) <br/> <br/> <br/> <b>--write-tabr</b> (<i>dump tab file on row domain</i>) <br/> <br/> <br/> <b>--dump-domc</b> (<i>dump column domain</i>) <br/> <br/> <br/> <b>--dump-domr</b> (<i>dump row domain</i>) <br/> <br/> <br/> These options work in conjunction with the <b>-ixm</b> <i>fname</i> option. Only the domains from the input matrix are read as if <b>--skeleton</b> was specified. <b>--write-tabc</b> assumes the input tab file envelopes the matrix column domain, and it outputs a new tab file restricted to that domain. <b>--write-tabr</b> acts analogously for the row domain. <b>--dump-domc</b> and <b>--dump-domr</b> respectively dump the column or row domain as a regular dump, outputting labels in case a tab file is specified.</p>
<p>These options are implemented as ensembles of other options. For example, <b>--dump-domr</b> <b>-imx</b> <i>fname</i> corresponds with <b>--dump-lines</b> <b>--transpose</b> <b>--skeleton</b>. <br/>
</p>
<p> <br/> <b>-imx-cat</b> &lt;fname&gt; (<i>concatenation matrix file</i>) <br/> <br/> <br/> <b>-imx-tree</b> &lt;fname&gt; (<i>concatenation cone file</i>) <br/> <br/> <br/> <b>--write-matrix</b> (<i>(deconcatenate) write matrices</i>) <br/> <br/> <br/> <b>-split-stem</b> &lt;str&gt; (<i>(deconcatenate) matrices file name stem</i>) <br/> <br/> <br/> <b>-cat-max</b> &lt;num&gt; (<i>(deconcatenate) write first &lt;num&gt; matrices</i>) <br/> <br/> <br/> <b>-imx-cat</b> is like <b>-imx</b> except that the input is assumed to contain multiple concatenated matrices. The matrices are dumped separated by the <i>cat separator</i> (cf. <b>-sep-cat</b>). Alternatively, the matrices can be written to different files using the <b>-split-stem</b> option. In this case it is possible to output each matrix in native format rather than as a dump by specifying <b>--write-matrix</b>. This makes mcxdump effectively act as a deconcatenator. In all cases (respectively dumping and writing matrices to either the same stream or multiple files) the number of matrices to be dumped can be limited with <b>-cat-max</b>.</p>
<p><b>-imx-tree</b> is like <b>-imx-cat</b> except that the input is assumed to be in cone format (the format output by <b>mclcm</b>). This format encodes a tree as a concatenation of matrices with nested domains. <b>mcxdump</b> will project all levels of this tree so that all row domains are the same as the bottom row domain. This implies that a set of nested clusterings (on different node sets, as the set of clusters of a given level is the node set of the next level) is transformed into a set of flattened clusterings, all on the same node set. If you do not want this to happen, simply use <b>-imx-cat</b>. <br/>
</p>
<p> <br/> <b>-sep-value</b> &lt;str&gt; (<i>node/value separator</i>) <br/> Set the node/value separator for line based row ensemble output. <br/>
</p>
<p> <br/> <b>-sep-field</b> &lt;str&gt; (<i>field separator</i>) <br/> Set the field separator for different row indices in a given column. <br/>
</p>
<p> <br/> <b>-sep-lead</b> &lt;str&gt; (<i>lead separator</i>) <br/> Set the lead separator. In the <b>--dump-lines</b> format it separates the leading column index from the following ensembl of row indices. It can be useful to make this different from the field separator. One can for example grep for columns that have more than one entry in a matrix mapping nodes to clusters. This will find nodes in overlap. <br/>
</p>
<p> <br/> <b>-sep-cat</b> &lt;str&gt; (<i>concatenation separator</i>) <br/> Set the separator that is used between matrix dumps when a concatenation of matrices is dumped. <br/>
</p>
<p> <br/> <b>-prefixc</b> &lt;str&gt; (<i>prefix column indices with &lt;str&gt;</i>) <br/> This can be useful when external row names cannot be numbers and when a label dictionary is not available or not appropriate. <br/>
</p>
<p> <br/> <b>-sort</b> size-{ascending,descending} (<i>concatenation separator</i>) <br/> Reorder the matrix columns prior to dumping, based on the number of nonzero entries in each column. Do not use this in conjunction with a tab file for the column domain. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcxload(1)</b>, <b>mcl(1)</b>, <b>mclfaq(7)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
