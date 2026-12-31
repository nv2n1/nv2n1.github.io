---

title: "ndmetis(1)"
name: "ndmetis"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndmetis/"
description: "ndmetis – manual page for ndmetis 5.1.0"
---

<p>ndmetis – manual page for ndmetis 5.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>ndmetis [options] &lt;filename&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Required parameters</dd>
</dl>
<dl> 
<dt>filename</dt> 
<dd>Stores the graph to be partitioned.</dd>
<dd>Optional parameters</dd></dl>
<p><b>-ctype</b>=<i>string</i></p>
<dl> 
 
<dd>Specifies the scheme to be used to match the vertices of the graph during the coarsening. The possible values are:</dd>
</dl>
<dl> 
<dt>rm</dt> 
<dd>- Random matching</dd> 
<dt>shem</dt> 
<dd>- Sorted heavy-edge matching [default]</dd>
</dl>
<p><b>-iptype</b>=<i>string</i> [applies only when <b>-ptype</b>=<i>rb]</i></p>
<dl> 
 
<dd>Specifies the scheme to be used to compute the initial bisection of the graph. The possible values are:</dd>
</dl>
<dl> 
<dt>edge</dt> 
<dd>- Separator from an edge cut</dd> 
<dt>node</dt> 
<dd>- Separator from a greedy node-based strategy [default]</dd>
</dl>
<p><b>-rtype</b>=<i>string</i></p>
<dl> 
 
<dd>Specifies the scheme to be used for refinement. The possible values are:</dd>
</dl>
<dl> 
<dt>1sided</dt> 
<dd>- 1-sided node-based refinement [default]</dd> 
<dt>2sided</dt> 
<dd>- 2-sided node-based refinement</dd>
</dl>
<p><b>-ufactor</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the maximum allowed load imbalance between the left and right partitions during each bisection. The load imbalanced is measured as the ratio of the 2*max(left,right)/(left+right), where left and right are the sizes of the respective partitions. A value of x indicates that the allowed load imbalance is 1+x/1000. Default is 200, indicating a load imbalance of 1.20.</dd>
</dl>
<p><b>-pfactor</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the minimum degree of the vertices that will be ordered last. If the specified value is x&gt;0, then any vertices with a degree greater than 0.1*x*(average degree) are removed from the graph, an ordering of the rest of the vertices is computed, and an overall ordering is computed by ordering the removed vertices at the end of the overall ordering. Default value is 0, indicating that no vertices are removed</dd>
</dl>
<p><b>-no2hop</b></p>
<dl> 
 
<dd>Specifies that the coarsening will not perform any 2-hop matchings when the standard matching fails to sufficiently contract the graph.</dd>
</dl>
<p><b>-nocompress</b></p>
<dl> 
 
<dd>Specifies that the graph should not be compressed by combining together vertices that have identical adjacency lists.</dd>
</dl>
<p><b>-ccorder</b></p>
<dl> 
 
<dd>Specifies if the connected components of the graph should first be identified and ordered separately.</dd>
</dl>
<p><b>-niter</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the maximum number of iterations for the refinement algorithms at each stage of the uncoarsening process. Default is 10.</dd>
</dl>
<p><b>-nseps</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the number of different separators that it will compute at each level of the nested dissection. The final separator that is used is the smallest one. Default is 1.</dd>
</dl>
<p><b>-nooutput</b></p>
<dl> 
 
<dd>Specifies that no ordering file should be generated.</dd>
</dl>
<p><b>-seed</b>=<i>int</i></p>
<dl> 
 
<dd>Selects the seed of the random number generator.</dd>
</dl>
<p><b>-dbglvl</b>=<i>int</i></p>
<dl> 
 
<dd>Selects the dbglvl.</dd>
</dl>
<p><b>-help</b></p>
<dl> 
 
<dd>Prints this message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ndmetis</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ndmetis</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ndmetis</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
