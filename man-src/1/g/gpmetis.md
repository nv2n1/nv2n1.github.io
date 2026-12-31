---

title: "gpmetis(1)"
name: "gpmetis"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpmetis/"
description: "gpmetis – manual page for gpmetis 5.1.0"
---

<p>gpmetis – manual page for gpmetis 5.1.0</p> <h2>SYNOPSIS</h2>
<pre><code>gpmetis [options] graphfile nparts</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Required parameters</dd>
</dl>
<dl> 
<dt>graphfile</dt> 
<dd>Stores the graph to be partitioned.</dd> 
<dt>nparts</dt> 
<dd>The number of partitions to split the graph.</dd>
<dd>Optional parameters</dd></dl>
<p><b>-ptype</b>=<i>string</i></p>
<dl> 
 
<dd>Specifies the scheme to be used for computing the k-way partitioning. The possible values are:</dd>
</dl>
<dl> 
<dt>rb</dt> 
<dd>- Recursive bisectioning</dd> 
<dt>kway</dt> 
<dd>- Direct k-way partitioning [default]</dd>
</dl>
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
 
<dd>Specifies the scheme to be used to compute the initial partitioning of the graph. The possible values are:</dd>
</dl>
<dl> 
<dt>grow</dt> 
<dd>- Grow a bisection using a greedy scheme [default for ncon=1]</dd> 
<dt>random</dt> 
<dd>- Compute a bisection at random [default for ncon&gt;1]</dd>
</dl>
<p><b>-objtype</b>=<i>string</i> [applies only when <b>-ptype</b>=<i>kway]</i></p>
<dl> 
 
<dd>Specifies the objective that the partitioning routines will optimize. The possible values are:</dd>
</dl>
<dl> 
<dt>cut</dt> 
<dd>- Minimize the edgecut [default]</dd> 
<dt>vol</dt> 
<dd>- Minimize the total communication volume</dd>
</dl>
<p><b>-no2hop</b></p>
<dl> 
 
<dd>Specifies that the coarsening will not perform any 2-hop matchings when the standard matching fails to sufficiently contract the graph.</dd>
</dl>
<p><b>-contig</b> [applies only when <b>-ptype</b>=<i>kway]</i></p>
<dl> 
 
<dd>Specifies that the partitioning routines should try to produce partitions that are contiguous. Note that if the input graph is not connected this option is ignored.</dd>
</dl>
<p><b>-minconn</b> [applies only when <b>-ptype</b>=<i>kway]</i></p>
<dl> 
 
<dd>Specifies that the partitioning routines should try to minimize the maximum degree of the subdomain graph, i.e., the graph in which each partition is a node, and edges connect subdomains with a shared interface.</dd>
</dl>
<p><b>-tpwgts</b>=<i>filename</i></p>
<dl> 
 
<dd>Specifies the name of the file that stores the target weights for each partition. By default, all partitions are assumed to be of the same size.</dd>
</dl>
<p><b>-ufactor</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the maximum allowed load imbalance among the partitions. A value of x indicates that the allowed load imbalance is 1+x/1000. For ptype=rb, the load imbalance is measured as the ratio of the 2*max(left,right)/(left+right), where left and right are the sizes of the respective partitions at each bisection. For ptype=kway, the load imbalance is measured as the ratio of max_i(pwgts[i])/avgpwgt, where pwgts[i] is the weight of the ith partition and avgpwgt is the sum of the total vertex weights divided by the number of partitions requested. For ptype=rb, the default value is 1 (i.e., load imbalance of 1.001). For ptype=kway, the default value is 30 (i.e., load imbalance of 1.03).</dd>
</dl>
<p><b>-ubvec</b>=<i>string</i></p>
<dl> 
 
<dd>Applies only for multi-constraint partitioning and specifies the per constraint allowed load imbalance among partitions. The required parameter corresponds to a space separated set of floating point numbers, one for each of the constraints. For example, for three constraints, the string can be &quot;1.02 1.2 1.35&quot; indicating a desired maximum load imbalance of 2%, 20%, and 35%, respectively. The load imbalance is defined in a way similar to ufactor. If supplied, this parameter takes priority over ufactor.</dd>
</dl>
<p><b>-niter</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the number of iterations for the refinement algorithms at each stage of the uncoarsening process. Default is 10.</dd>
</dl>
<p><b>-ncuts</b>=<i>int</i></p>
<dl> 
 
<dd>Specifies the number of different partitionings that it will compute. The final partitioning is the one that achieves the best edgecut or communication volume. Default is 1.</dd>
</dl>
<p><b>-nooutput</b></p>
<dl> 
 
<dd>Specifies that no partitioning file should be generated.</dd>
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
<p>The full documentation for <b>gpmetis</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gpmetis</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gpmetis</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
