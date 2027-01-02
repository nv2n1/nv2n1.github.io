---
title: "clmmate(1)"
name: "clmmate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmmate/"
description: "clm_mate – compute best matches between two clusterings"
---

<p>clm_mate – compute best matches between two clusterings</p>
<p>clmmate is not in actual fact a program. This manual page documents the behaviour and options of the clm program when invoked in mode <i>mate</i>. The options <b>-h</b>, <b>--apropos</b>, <b>--version</b>, <b>-set</b>, <b>--nop</b> are accessible in all <b>clm</b> modes. They are described in the <b>clm</b> manual page.</p> <h2>SYNOPSIS</h2>
<pre><code>clm mate [-o fname (output file name)] [-b (omit headers)] [--one-to-many (require multiple hits in &lt;clfile1&gt;)] [-h (print synopsis, exit)] [--apropos (print synopsis, exit)] [--version (print version, exit)] &lt;clfile1&gt; &lt;clfile2&gt;</code></pre><h2>DESCRIPTION</h2><p><b>clm mate</b> computes for each cluster X<b> in clfile1</b> all clusters Y<b> in clfile2</b> that have non-empty intersection and outputs a line with the data points listed below.</p>

<pre>   overlap(X,Y)               # 2 * size(meet(X,Y)) / (size(X)+size(Y))
   index(X)                   # name of cluster
   index(Y)                   # name of cluster
   size(meet(X,Y))
   size(X-Y)                  # size of left difference
   size(Y-X)                  # size of right difference
   size(X)
   size(Y)
   projection(X, clfile2)     # see below
   projection(Y, clfile1)     # see below</pre>
<p>The projected size of a cluster X<b> relative to a clustering K</b> is simply the sum of all the nodes shared between any cluster Y<b> in K</b> and X<b>, duplications allowed. For example, the projected size of</b> <b>(0,1)</b> relative to {(0,2,4), (1,4,9), (1,3,5)}<b> equals 3</b>.</p>
<p>The overlap between X<b> and Y</b> is exactly 1.0 if the two clusters are identical, and for nearly identical clusterings the score will be close to 1.0.</p>
<p>All of this information can also be obtained from the contingency matrix defined for two clusterings. The [i,j]<b> row-column entry in a contigency matrix between</b> <b>to clusterings gives the number of entries in the intersection</b> <b>between cluster i</b> and cluster j<b> from the respective</b> <b>clusterings. The other information is implicitly present;</b> <b>the total number of nodes in clusters i</b> and j<b></b> <b>for example can be obtained as the sum of entries in row i</b> and column j<b> respectively, and the difference counts</b> <b>can then be obtained by subtracting the intersection count.</b> <b>The contingency matrix can easily be computed using </b><b>mcx</b><b>;</b> <b>e.g.</b></p>

<pre>mcx /clfile2 lm /clfile1 lm tp mul /ting wm</pre>
<p>will create the contingency matrix in mcl matrix format in the file ting<b>, where columns range over the clusters</b> <b>in clfile1</b>.</p>
<p>The output can be put to good use by sorting it numerically on that first score field. It is advisable to use a stable sort routine (use the <b>-s</b> option for UNIX sort) From this information one can quickly extract the closest clusters between two clusterings.</p> <h2>OPTIONS</h2><p> <br/> <b>-o</b> fname (<i>output file name</i>) <br/> Specify the name of the output file. <br/>
</p>
<p> <br/> <b>-b</b> (<i>omit headers</i>) <br/> Batch mode, omit column names. <br/>
</p>
<p> <br/> <b>--one-to-many</b> (<i>require multiple hits in &lt;clfile1&gt;</i>) <br/> Do not output information for clusters in the first file that are subset of a cluster in the second file. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
