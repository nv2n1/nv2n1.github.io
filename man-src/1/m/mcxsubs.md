---
title: "mcxsubs(1)"
name: "mcxsubs"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxsubs/"
description: "mcxsubs – extract submatrices (subgraphs) of a matrix (graph)."
---

<p>mcxsubs – extract submatrices (subgraphs) of a matrix (graph).</p>
<p><b>mcxsubs</b> can be used to inspect local cluster structure in a graph, for example by looking at the subgraph induced by a single cluster or a couple of clusterings, or the edge set where all tail nodes are from a set of domains and all head nodes are from the complement of this set, and many other variants and refinements.</p>
<p>Additionally, mcxsubs enables</p>
<p> <br/> • selecting matrix entries based on value. <br/> <br/> <br/> • making the result characteristic (set all nonzero values to 1.0). <br/> <br/> <br/> • pruning empty columns and empty rows. <br/> <br/> <br/> • transposing the result. <br/> <br/> <br/> • remapping the indices of the result to consecutive indices. <br/> <br/> <br/> • and other miscellaneous operations. <br/>
</p> <h2>SYNOPSIS</h2>
<p>mcxsubs -imx &lt;fname&gt; [options] &lt;specs&gt;+</p><p>mcxsubs -imx &lt;fname&gt; (input matrix) [-dom &lt;fname&gt; (domain matrix)] [-tf spec (apply tf-spec to input matrix)] [--block (use block matrix)] [--blockc (use complement of block matrix)] [--skin-read (read domain structure without entries)] [--extend (read extended submatrices)] [-tab (read tab file)] [--from-disk (space/speed optimizer)] [-out &lt;fname&gt; (special purpose output file name)] [-efac &lt;num&gt; (random edge selection)] [-dfac &lt;num&gt; (random domain selection)] [-rfac &lt;num&gt; (random column selection)] [-cfac &lt;num&gt; (random row selection)] [--rand-discard (remove random selections)] [--rand-merge (merge random selections)] [--rand-intersect (intersect random selections)] [--rand-exclusive (only random selections)] [-tag-digits k (set precision)] [--tag (tag nodes)] &lt;specs&gt;+</p><p>If you are a frequent mcxsubs user with very large graphs, consider converting the input matrix into binary format using mcxconvert and then using the mcxsubs --from-disk option. This should give you a 400-fold speed gain.</p><h2>DESCRIPTION</h2><p><b>mcxsubs</b> lets you extract submatrices/subgraphs corresponding with index sets and (possibly) sets of domains from a given domain matrix (e.g. a matrix representing a clustering). Columns and rows of the target submatrix can be specified both independently and simultaneously, and can be specified as unions of simple index and domain ranges and complements of these.</p>
<p>Because a submatrix or subgraph specification is composed of type, location, column, row, index, and set specifications, the word specification is abbreviated as spec. Multiple submatrices can be specified simultaneously. A submatrix is created for each submatrix spec. Everything encountered after the <b>mcxsubs</b> options are exhausted should be a spec. The syntax of specs is described in the <b>SUBMATRIX SPECIFICATIONS</b> section. By default, the domains of the submatrix will be set to the domains as described in the specification. This can be changed using the <i>uni</i> directives from the <b>fin</b> part.</p> <h2>OPTIONS</h2><p> <br/> <b>-imx</b> &lt;fname&gt; (<i>input matrix</i>) <br/> Submatrices will all be selected from the matrix in file &lt;fname&gt;<i>.</i> <i>This option is obligatory, and throughout this manual its argument</i> <i>is called the </i><i>source matrix</i><i>.</i> <br/>
</p>
<p> <br/> <b>-dom</b> &lt;fname&gt; (<i>domain matrix</i>) <br/> Submatrices are specified in terms of sets (or domains) of indices. These sets are specified by (the label of) the vectors from the matrix given by this options. <br/>
</p>
<p> <br/> <b>--block</b> (<i>use block matrix</i>) <br/> This replaces the input matrix by the block diagonal matrix induced by the domain matrix specified by the <b>-dom</b> option. It works by including a block for each domain in the domain matrix, and will work if there are overlapping domains. That is, it will not include overlapping parts more than once. The output file name can either be specified in the submatrix specification language using the <b>out</b>(<i>fname</i>) directive, or with the <b>-out</b> option. <br/>
</p>
<p> <br/> <b>--blockc</b> (<i>use complement of block matrix</i>) <br/> This replaces the input matrix by the complement of the block diagonal matrix described above, and selection of the output name is exactly the same. <br/>
</p>
<p> <br/> <b>--skin-read</b> (<i>read domain structure without entries</i>) <br/> This reads a skeleton matrix by only considering its domain structure and not reading any entries, pertaining to the matrix specified by the <b>-imx</b> option. Transform the input matrix values according to the syntax described in <b>mcxio(5)</b>. <br/>
</p>
<p> <br/> <b>-tab</b> (<i>read tab file</i>) <br/> Read a tab file. Its domain can be used by the t<i> and T</i> indicators. <br/>
</p>
<p> <br/> <b>--extend</b> (<i>read extended submatrices</i>) <br/> This causes the selection of submatrices where either a row index is in the selected row domain or a columns index is in the selected column domain or both. Equivalently it only excludes matrix entries for which neither the column nor row index is in the selected domains. The resulting matrix has both domains equal to the source matrix. <br/>
</p>
<p> <br/> <b>-out</b> &lt;fname&gt; (<i>special purpose output file name</i>) <br/> This specifies an output name that can be used for special purposes. Normally, output file names are specified in the submatrix specification using the <b>out</b>(<i>fname</i>) directive. <br/>
</p>
<p> <br/> <b>-efac</b> &lt;num&gt; (<i>random edge selection</i>) <br/> <i>num</i> should be inbetween zero and one. It denotes the probability with which each edge is selected. <br/>
</p>
<p> <br/> <b>-dfac</b> &lt;num&gt; (<i>random domain selection</i>) <br/> <i>num</i> should be inbetween zero and one. It denotes the probability with which entries in the domains will make it into the randomized selection used for subsequent processing. By default the randomized selection is intersected with whatever the other selection criteria (if any) yield, i.e. the behaviour under the <b>--rand-intersect</b> option.</p>
<p>If the column and row domain are identical, they are submitted to the same selection process and will end up identical. If you don't want this, use <b>-rfac</b> and <b>-cfac</b> separately.</p>
<p>If you just want a randomized selection, doing</p>

<pre>mcxsubs -imx foo -dfac 0.5 'out(foo.rnd)'</pre>
<p>will not yield the expected result. Randomized selections only work if a domain has explicitly been specified. The minimal way to achieve this is the following:</p>

<pre>mcxsubs -imx foo -dfac 0.5 'dom(cr), out(foo.rnd)'</pre>

<p> <br/> <b>-rfac</b> &lt;num&gt; (<i>random column selection</i>) <br/> As <b>-dfac</b>, limited to the column domain. <br/>
</p>
<p> <br/> <b>-cfac</b> &lt;num&gt; (<i>random row selection</i>) <br/> As <b>-dfac</b>, limited to the row domain. <br/>
</p>
<p> <br/> <b>--rand-merge</b> (<i>merge random selections</i>) <br/> The random selection(s) of domains identify parts of the matrix that will be merged with the result of the main selection process (default). <br/>
</p>
<p> <br/> <b>--rand-discard</b> (<i>remove random selections</i>) <br/> The random selection(s) of domains identify parts of the matrix that will be removed from the result of the main selection process. <br/>
</p>
<p> <br/> <b>--rand-intersect</b> (<i>intersect random selections</i>) <br/> The random selection(s) of domains identify parts of the matrix that will be intersected with the result of the main selection process. This is the default. <br/>
</p>
<p> <br/> <b>--rand-exclusive</b> (<i>only random selections</i>) <br/> The random selection(s) of domains identify parts of the matrix from which the result of the main selection process will be removed. <br/>
</p>
<p> <br/> <b>-tag-digits</b> k (<i>set precision</i>) <br/> Sets the precision for tagged output. Setting it to <b>-tag-digits</b> <b>-1</b> disables the output of values altogether - only the node indices and the cluster indices are written. <br/>
</p>
<p> <br/> <b>--tag</b> (<i>tag nodes</i>) <br/> Each node in the column (tail node) listing of the matrix (graph) spec is tagged with the domain it is in. This requires the use of the <b>-dom</b> option. This output mode, called <i>tagged matrix</i>, is currently not recognized by any of the <b>mcl</b>/<b>mcx</b> input routines. It is present to facilitate easier visual inspection of clustering results. <br/>
</p>
<p> <br/> <b>--from-disk</b> (<i>space/speed optimizer</i>) <br/> Use this if the input graph is in binary format, or if the input graph is very large and the subgraph(s) to extract are small in comparison, or if the available memory does not comfortably exceed the size of the graph.</p>
<p>The effect of this option is that the subgraph will be read directly from disk, without reading in the entire graph in advance. This will be done repeatedly for all subgraphs that are specified.</p>
<p>This option reduces memory consumption to the size of the subgraph(s) to be extracted.</p>
<p>For graphs in interchange format, the speed gain is not dramatic. If more than one subgraph is specified, there will most likely be a loss in speed.</p>
<p>With input graphs in binary format, <b>mcxsubs</b> will be *very* much faster, to the extent of 400-fold speed gains. It does not matter whether more than one subgraph is specified. <br/>
</p> <h2>SUBMATRIX SPECIFICATIONS</h2><p>A submatrix or subgraph spec may contain a number of spec parts. Each part is specified in a function-style notation. Different parts are separated by commas. Parts may occur multiple times, but for most parts only the last one specified will be effective. The spec parts are the following: <b>dom</b>, <b>ext</b>, <b>val</b>, <b>size</b>, <b>fin</b>, and <b>out</b>. These are described below in the sections DOMAINS, EXTENSION, VALUES, SIZE, FINALIZE and OUTPUT.</p>
<p><b>DOMAINS</b> <br/> The domain part is specified as</p>
<p><b>dom</b>(<i>X</i> &lt;, <i>Y</i>(<i>ispec</i>) &gt;+)</p>
<p>Here <i>X</i> is the row/column indicator. Rows are indicated with either r<i> or R</i>, columns are indicated with either c<i> or C</i>. <i>X</i> may contain one or two indicators, with a single indicator per column domain and row domain allowed. Uppercase indicators indicate that the complement is being specified relative to the corresponding domain in the target matrix.</p>
<p><i>Y</i> is the type indicator, it is exactly one of i<i>, I</i>, d<i>, D</i>, c<i>, r</i>, t<i>, or T</i>. The i/I<i> indicators specify</i> <i>that </i><i>ispec</i><i> contains a simple index specifation.</i> <i>The d/D</i><i> specify that </i><i>ispec</i><i> contains domain indices.</i> <i></i><i>ispec</i><i> must contain a comma-separated list of integers or</i> <i>integer ranges (e.g. 2, 5, 4-8).</i> <i>c</i><i> and r</i><i> are restricted indicators that refer</i> <i>to the domains in the </i><i>domain matrix</i><i>.</i> <i>t</i><i> and T</i><i> are restricted indicators that refer</i> <i>to the domain encoded in the tab file as specified by the</i> <i></i><b>-tab</b><i> option. Their usage is described further below.</i></p>
<p>For domain specifications (d/D<i>) the columns indexed by</i> <i>these integers in the matrix specified in the </i><b>-dom</b><i></i> <i>option will be fetched and merged. If </i><b>-dom</b><i> was not used</i> <i>the target matrix itself (as specified by the </i><b>-imx</b><i> option) will be</i> <i>used. For simple specifications</i> <i>(i/I</i><b>) the result is simply the list of integers itself. Uppercase</b> <b>indicators indicate that the complement is being specified.</b></p>
<p>Examples:</p>
<p> <br/> dom(cr, i(0-6,10,11-14))<b></b> <b></b> <br/> Principal submatrix on indices 0-6, 10, and 11-14 - all column and row indices are from this set. Equivalently, this encodes the subgraph on nodes 0-6, 10, 11-14. The 'c' stands for column, the 'r' for row, and the 'i' for index. It is also possible to specify a 'd' part (standing for domain), this is shown further below. <br/>
</p>
<p> <br/> dom(c, i(0-6,10,11-14)), dom(r, i(1-6,10,11-14))<b></b> <b></b> <br/> Equivalent (but less clear) spec of the above. <br/>
</p>
<p> <br/> dom(cR, i(0-6,10,11-14))<b></b> <b></b> <br/> Matrix with column indices in 0-6, 10, 11-14, and row indices in the complement of this set. Corresponds with all edges going <i>out</i> from the set 0-6, 10, 11-14. Complements are triggered by the use of a capital; see the next examples. <br/>
</p>
<p> <br/> dom(c, i(0-6,10,11-14)), dom(R, i(1-6,10,11-14))<i></i> <i></i> <br/> <br/> <br/> dom(c, i(0-6,10,11-14)), dom(r, I(1-6,10,11-14))<i></i> <i></i> <br/> <br/> <br/> Both these examples are equivalent to the previous one. In the last example, the capital 'I' indicates that the complement should be taken. In this example, 'r' combined with 'I' has the same effect as 'R' combined with 'i'. <br/>
</p>
<p> <br/> dom(c, d(3,5-9)), dom(r, d(8-14), i(10-30))<i></i> <i></i> <br/> Column indices are taken from the domains 3, 5-9 (from the domain matrix specified by <b>-dom</b>), row indices are taken from domains 8-14 plus the indices 10-30. <br/>
</p>
<p> <br/> dom(cR, d(0-2))<b></b> <b></b> <br/> Column indices are all indices from domains 0-2, row indices are all other indices. This gives all edges going <i>out</i> from domains 0-2.</p>
<p>The use of 'D' is analogous to that of 'C', 'R', and 'I'. Thus, D(0-3,8,21-30)<i> specifies all indices which are in the</i> <i>complement of the set formed by taking the union of</i> <i>domains 0-3,8,21-30.</i> <br/>
</p>
<p>The c<i> and r</i> indicators must be followed by a pair of matching parentheses. They specify to take respectively the column domain and the row domain of the domain matrix (cf. <b>-dom</b>).</p>
<p>The t<b> and T</b> indicators must be followed by a pair of matching parentheses. They specify to take the domain found in the tab file or its complement.</p>
<p>As seen above, indices (either representing themselves or domains) are entered as comma-separated lists of single indices, ranges of indices (which may overlap), or staircases of indices (lists of indices with a fixed increment inbetween successive indices). The union of the corresponding elements is taken and passed along. Before anything else, the result set is replaced by its complement if 'I' is specified (for simple indices) or 'D' is specified (for domains). If there is both an index and a set spec string, the union of the results of both is taken and passed along. If the latter result is passed to either 'C' or 'R', it is replaced by its complement.</p>
<p>A range is specified e.g. as 10-14<b> and it is inclusive, denoting</b> <b>in this case the indices {10,11,12,13,14}</b>.</p>
<p><b>EXTENSION</b> <br/> The extension part is specified as</p>
<p><b>ext</b>( &lt; <b>disc</b>(<i>k</i>) | <b>cdisc</b>(<i>k</i>) | <b>rdisc</b>(<i>k</i>) &gt;)</p>
<p>This option requires the input matrix to be held in memory. This implies it will not work with the <b>--from-disk</b> option.</p>
<p>This <i>assumes that the input matrix encodes a graph</i>, so the column and row domains must be equal. It will take the currently selected domain (column domain for <b>disc</b> and <b>cdisc</b>, row domain for <b>rdisc</b>), and add all nodes to it that are reachable in <i>k</i> steps. The <b>disc</b> variant replaces both column and row domains by the extended domain, the other variants just change a single domain.</p>
<p>Setting <i>k</i> to -1<i> results in adding </i><i>all</i><i> nodes that</i> <i>can be reached from the start domain.</i></p>
<p><b>VALUES</b> <br/> The value part is specified as</p>
<p><b>val</b>(&lt;tf-spec&gt;)</p>
<p>It transforms or removes values according to <i>&lt;tf-spec&gt;</i>. Refer to <b>mcxio(5)</b> for a description of the transformation specification syntax and the available transformation primitives.</p>
<p><b>SIZE</b> <br/> The size part is specified as</p>
<p><b>size</b>( &lt; <b>lt</b>(<i>x</i>) | <b>ceil</b>(<i>x</i>) | <b>gq</b>(<i>x</i>) | <b>rmgq</b>(<i>x</i>) &gt; + )</p>
<p>Where <i>x</i> is a nonnegative integer, and multiple specifications are separated by commas. The strings 'lt', 'lq', 'gq', 'gt', respectively denote <i>less than</i>, <i>less than or equal to</i>, <i>greater than or equal to</i>, and <i>greater than</i>.</p>
<p>This prunes or removes column vectors based on their size. If <b>lt</b> is used, column vectors are removed if the number of entries exceeds the specified bound. If <b>gq</b> is used, vectors are discarded if the number of entries is smaller than the specified bound. If a column vector has an excess of entries over the bound specified by <b>ceil</b>, the smallest entries are removed. Ties are not arbitrarily broken, implying that the resulting vector may still have more entries than the specified bound.</p>
<p><b>FINALIZE</b> <br/> The finalize part is specified as <b>fin</b>( &lt; <i>key</i> &gt; ) where <i>key</i> is a string and multiple keys are separated by commas. The corresponding actions are generally applied to the matrix that was extracted according to the domain and value specifications. Exceptions are indicated below. Currently, there is a fixed order in which actions are considered, corresponding with the order in which they are listed below.</p>
<p> <br/> skel <br/> This creates an empty submatrix on the specified domains, and does <i>not</i> fill it with the corresponding entries from the source matrix. Options from the <b>fin</b> part that affect the column and row domains of a matrix will still be in effect. <br/>
</p>
<p> <br/> uni <br/> <br/> <br/> unir <br/> <br/> <br/> unic <br/> <br/> <br/> After the submatrix is selected from the source matrix, its domains are changed to mirror one or both of the domains of the source matrix. <br/>
</p>
<p> <br/> tp <br/> The resulting submatrix is replaced by its transpose. <br/>
</p>
<p> <br/> cc <br/> The resulting submatrix is made characteristic. <br/>
</p>
<p> <br/> scrubc <br/> <br/> <br/> scrubr <br/> <br/> <br/> scrubg <br/> <br/> <br/> scrub <br/> <br/> <br/> Domains are shrunk if there are no corresponding entries in the matrix. This is done for both domains if scrub<b> is specified, for the</b> <b>column domain if scrubc</b> is specified, and for the row domain if scrubr<b> is specified. Thus, with scrubc</b> columns are removed from the domain and the matrix if they are empty. With scrubg<b> the union of the resulting domains is taken.</b> <br/>
</p>
<p> <br/> mapc <br/> <br/> <br/> mapr <br/> <br/> <br/> map <br/> <br/> <br/> The appropriate domains are mapped onto consecutive indices starting at zero. <br/>
</p>
<p><b>OUTPUT</b> <br/> The output part is specified as <b>out</b>( <i>fname</i> &lt;, <i>key</i> &gt;* ) that is, the <i>fname</i> option is obligatory if the <b>out</b> part is specified. Currently, key can be a single directive, namely <b>wb</b> specifying that the resulting matrix should be output in binary format.</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcx(1)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
