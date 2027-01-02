---
title: "allpairs_multicore(1)"
name: "allpairs_multicore"
section: "1"
letter: "a"
url: "/docs/linux/man/1-allpairs_multicore/"
description: "allpairs_multicore – executes All-Pairs workflow in parallel on a multicore machine"
---

<p><b>allpairs_multicore</b> - executes All-Pairs workflow in parallel on a multicore machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>allparis_multicore [options] &lt;set A&gt; &lt;set B&gt; &lt;compare function&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>allpairs_multicore</b> computes the Cartesian product of two sets (<b></b><i>&lt;set A&gt;</i><b></b><i> and </i><b></b><i>&lt;set B&gt;</i><b></b><i>), generating a matrix where each cell</i> <i>M[i,j] contains the output of the function F (</i><b></b><i>&lt;compare function&gt;</i><b></b><i>) on</i> <i>objects A[i] (an item in </i><b></b><i>&lt;set A&gt;</i><b></b><i>) and B[j] (an item in</i> <i></i><b></b><i>&lt;set B&gt;</i><b></b><i>). The resulting matrix is displayed on the standard output,</i> <i>one comparison result per line along with the associated X and Y indices.</i></p>
<p>For large sets of objects, <b>allpairs_multicore</b> will use as many cores as you have available, and will carefully manage virtual memory to exploit locality and avoid thrashing. Because of this, you should be prepared for the results to come back in any order. If you want to further exploit the parallelism of executing All-Pairs workflows on multiple (multicore) machines, please refer to the <b>allpairs_master(1)</b> utility.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -b,--block-size=<i>&lt;items&gt;</i></b></dt> 
<dd>Block size: number of items to hold in memory at once. (default: 50% of RAM)</dd> 
<dt><b> -c,--cores=<i>&lt;cores&gt;</i></b></dt> 
<dd>Number of cores to be used. (default: # of cores in machine)</dd> 
<dt><b> -e,--extra-args=<i>&lt;args&gt;</i></b></dt> 
<dd>Extra arguments to pass to the comparison program.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Display this message.   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>Let's suppose you have a whole lot of files that you want to compare all to each other, named a, b, c, and so on. Suppose that you also have a program named compareit) that when invoked as compareit a b will compare files a and b and produce some output summarizing the difference between the two, like this:</p>

<dl> 
 
<dd> <pre> a b are 45 percent similar</pre> </dd>
</dl>
<p>To use the allpairs framework, create a file called set.list that lists each of your files, one per line:</p>

<dl> 
 
<dd> <pre> a
 b
 c
 ...</pre> </dd>
</dl>
<p>Then, invoke <b>allpairs_multicore</b> like this:</p>

<dl> 
 
<dd> <pre> % allpairs_multicore set.list set.list compareit</pre> </dd>
</dl>
<p>The framework will carry out all possible comparisons of the objects, and print the results one by one (note that the first two columns are X and Y indices in the resulting matrix):</p>

<dl> 
 
<dd> <pre> 1	1	a a are 100 percent similar
 1	2	a b are 45 percent similar
 1	3	a c are 37 percent similar
 ...</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li>The Cooperative Computing Tools (<b>&quot;http://ccl.cse.nd.edu/software/manuals&quot;</b>)</li> <li>All-Pairs User Manual (<b>&quot;http://ccl.cse.nd.edu/software/manuals/allpairs.html&quot;</b>)</li> <li><b>allpairs_master(1)</b>    </li>
</ul>
