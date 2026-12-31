---

title: "nodeset(1)"
name: "nodeset"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodeset/"
description: "nodeset – compute advanced nodeset operations"
---

<p>nodeset – compute advanced nodeset operations</p> <h2>SYNOPSIS</h2>
<pre><code>nodeset [OPTIONS] [COMMAND] [nodeset1 [OPERATION] nodeset2|...]</code></pre><h2>DESCRIPTION</h2>
<p>Note: <b>nodeset</b> and <b>cluset</b> are the same command.</p>
<p><b>nodeset</b> is a utility command provided with the ClusterShell library which implements some features of ClusterShell's NodeSet and RangeSet Python classes. It provides easy manipulation of 1D or nD-indexed cluster nodes and node groups.</p>
<p>Also, <b>nodeset</b> is automatically bound to the library node group resolution mechanism. Thus, it is especially useful to enhance cluster aware administration shell scripts.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b><i> GROUPSOURCE,<b></b></i><b><b> --groupsource</b><b>=</b></b><i><b>GROUPSOURCE</b></i></dt> 
<dd>optional <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) group source to use</dd> 
<dt><b>--groupsconf<b>=</b></b><i><b>FILE</b></i></dt> 
<dd>use alternate config file for <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5)</dd>
</dl>

<dl> 
<dt><b>Commands:</b></dt> 

</dl> <dl> 
<dt><b>-c<b>,</b><b> --count</b></b></dt> 
<dd>show number of nodes in nodeset(s)</dd> 
<dt><b>-e<b>,</b><b> --expand</b></b></dt> 
<dd>expand nodeset(s) to separate nodes (see also -S <i>SEPARATOR</i>)</dd> 
<dt><b>-f<i>,</i><b> --fold</b></b></dt> 
<dd>fold nodeset(s) (or separate nodes) into one nodeset</dd> 
<dt><b>-l<b>,</b><b> --list</b></b></dt> 
<dd>list node groups, list node groups and nodes (<b>-ll</b>) or list node groups, nodes and node count (<b>-lll</b>). When no argument is specified at all, this command will list all node group names found in selected group source (see also -s <i>GROUPSOURCE</i>). If any nodesets are specified as argument, this command will find node groups these nodes belong to (individually). Optionally for each group, the fraction of these nodes being member of the group may be displayed (with <b>-ll</b>), and also member count/total group node count (with <b>-lll</b>). If a single hyphen-minus (-) is given as a nodeset, it will be read from standard input.</dd> 
<dt><b>-L<b>,</b><b> --list-all</b></b></dt> 
<dd>list node groups from all group sources (<b>-LL</b> shows nodes and <b>-LLL</b> adds node count). Like <b>-l</b>, if any nodesets are specified as argument, this command will find node groups these nodes belong to (individually).</dd> 
<dt><b>-r<b>,</b><b> --regroup</b></b></dt> 
<dd>fold nodes using node groups (see -s <i>GROUPSOURCE</i>)</dd> 
<dt><b>--index<b>=</b></b><i><b>NODE</b></i></dt> 
<dd>output the index of NODE in the nodeset (reverse of -I/--slice)</dd> 
<dt><b>--list-sources<b>,</b><b> --groupsources</b></b></dt> 
<dd>list all active group sources (see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5))</dd>
</dl>
<dl> 
<dt><b>Operations:</b></dt> 

</dl> <dl> 
<dt><b>-x</b><i> SUB_NODES,<b></b></i><b><b> --exclude</b><b>=</b></b><i><b>SUB_NODES</b></i></dt> 
<dd>exclude specified nodeset</dd> 
<dt><b>-i</b><i> AND_NODES,<b></b></i><b><b> --intersection</b><b>=</b></b><i><b>AND_NODES</b></i></dt> 
<dd>calculate nodesets intersection</dd> 
<dt><b>-X</b><i> XOR_NODES,<b></b></i><b><b> --xor</b><b>=</b></b><i><b>XOR_NODES</b></i></dt> 
<dd>calculate symmetric difference between nodesets</dd>
</dl>
<dl> 
<dt><b>Options:</b></dt> 

</dl> <dl> 
<dt><b>-a<b>,</b><b> --all</b></b></dt> 
<dd>call external node groups support to display all nodes</dd> 
<dt><b>--autostep<b>=</b></b><i><b>AUTOSTEP</b></i></dt> 
<dd>enable a-b/step style syntax when folding nodesets, value is min node count threshold (integer '4', percentage '50%' or 'auto'). If not specified, auto step is disabled (best for compatibility with other cluster tools). Example: autostep=4, &quot;node2 node4 node6&quot; folds in node[2,4,6] but autostep=3, &quot;node2 node4 node6&quot; folds in node[2-6/2].</dd> 
<dt><b>-d<b>,</b><b> --debug</b></b></dt> 
<dd>output more messages for debugging purpose</dd> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>be quiet, print essential output only</dd> 
<dt><b>-R<b>,</b><b> --rangeset</b></b></dt> 
<dd>switch to RangeSet instead of NodeSet. Useful when working on numerical cluster ranges, e.g. 1,5,18-31</dd> 
<dt><b>-G<b>,</b><b> --groupbase</b></b></dt> 
<dd>do not display group source prefix (always <i>@groupname</i>)</dd> 
<dt><b>-S</b><i> SEPARATOR,<b></b></i><b><b> --separator</b><b>=</b></b><i><b>SEPARATOR</b></i></dt> 
<dd>separator string to use when expanding nodesets (default: ' ')</dd> 
<dt><b>-O</b><i> FORMAT,<b></b></i><b><b> --output-format</b><b>=</b></b><i><b>FORMAT</b></i></dt> 
<dd>output format (default: '%s')</dd> 
<dt><b>-I</b><i> SLICE_RANGESET,<b></b></i><b><b> --slice</b><b>=</b></b><i><b>SLICE_RANGESET</b></i></dt> 
<dd>return sliced off result; examples of SLICE_RANGESET are &quot;0&quot; for simple index selection, or &quot;1-9/2,16&quot; for complex rangeset selection</dd> 
<dt><b>--split<b>=</b></b><i><b>MAXSPLIT</b></i></dt> 
<dd>split result into a number of subsets</dd> 
<dt><b>--contiguous</b></dt> 
<dd>split result into contiguous subsets (i.e. for nodeset, subsets will contain nodes with same pattern name and a contiguous range of indexes, like foobar[1-100]; for rangeset, subsets consist of contiguous index ranges)</dd> 
<dt><b>--axis<b>=</b></b><i><b>RANGESET</b></i></dt> 
<dd>for nD nodesets, fold along provided axis only. Axes are indexed from 1 to n and can be specified here either using the rangeset syntax, e.g. '1', '1-2', '1,3', or by a single negative number meaning that the index is counted from the end. Because some nodesets may have several different dimensions, axis indices are silently truncated to fall in the allowed range.</dd> 
<dt><b>--pick<b>=</b></b><i><b>N</b></i></dt> 
<dd>pick N node(s) at random in nodeset</dd>
</dl>
<p>For a short explanation of these options, see <b>-h, --help</b>.</p>
<p>If a single hyphen-minus (-) is given as a nodeset, it will be read from standard input.</p> <h2>EXTENDED PATTERNS</h2>
<p>The <b>nodeset</b> command benefits from ClusterShell NodeSet basic arithmetic addition. This feature extends recognized string patterns by supporting operators matching all Operations seen previously. String patterns are read from left to right, by processing any character operators accordingly.</p> <dl> 
<dt><b>Supported character operators</b></dt> 

</dl> <dl> 
<dt><b><b>,</b></b></dt> 
<dd>indicates that the <i>union</i> of both left and right nodeset should be computed before continuing</dd> 
<dt><b><b>!</b></b></dt> 
<dd>indicates the <i>difference</i> operation</dd> 
<dt><b><b>&amp;</b></b></dt> 
<dd>indicates the <i>intersection</i> operation</dd> 
<dt><b><b>^</b></b></dt> 
<dd>indicates the <i>symmetric difference</i> (XOR) operation</dd>
</dl>
<p>Care should be taken to escape these characters as needed when the shell does not interpret them literally.</p>
<dl> 
<dt><b>Examples of use of extended patterns</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[0-7],node[8-10]</b></dt> 

</dl>
<pre>node[0-10]</pre>
 <dl> 
<dt><b>$ nodeset -f node[0-10]!node[8-10]</b></dt> 

</dl>
<pre>node[0-7]</pre>
 <dl> 
<dt><b>$ nodeset -f node[0-10]&amp;node[5-13]</b></dt> 

</dl>
<pre>node[5-10]</pre>
 <dl> 
<dt><b>$ nodeset -f node[0-10]^node[5-13]</b></dt> 

</dl>
<pre>node[0-4,11-13]</pre>

<dl> 
<dt><b>Example of advanced usage</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f @gpu^@slurm:bigmem!@chassis[1-9/2]</b></dt> 

</dl>
<p>This computes a folded nodeset containing nodes found in groups @gpu and @slurm:bigmem, but not in both, minus the nodes found in odd chassis groups from 1 to 9.</p>
<dl> 
<dt><b>&quot;All nodes&quot; extension</b></dt> 
<dd>The <b>@*</b> and <b>@SOURCE:*</b> special notations may be used in extended patterns to represent all nodes (in SOURCE) according to the <i>all</i> external shell command (see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5)) and are equivalent to:</dd>
</dl> <dl> 
<dt><b>$ nodeset [-s SOURCE] -a -f</b></dt> 

</dl>
<dl> 
<dt><b>Group names in expressions</b></dt> 
<dd>The <b>@@SOURCE</b> notation may be used to access all group names from the specified SOURCE (or from the default group source when just <b>@@</b> is used) in node set expressions; this works with either file-based group sources or with external group sources that have the <i>list</i> or <i>mapall</i> upcall defined (see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5)):</dd>
</dl> <dl> 
<dt><b>$ nodeset -f @@rack</b></dt> 

</dl>
<pre>J[1-3]</pre>

<h2>NODE WILDCARDS</h2>
<p>Any wildcard mask found is matched against all nodes from the group source (see <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5) and the <b>-a/--all</b> option above). <b>*</b> means match zero or more characters of any type; <b>?</b> means match exactly one character of any type. This can be especially useful for server farms, or when cluster node names differ.</p> <dl> 
<dt><b>Say that your group configuration is set to return the following &quot;all nodes&quot;:</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f -a</b></dt> 

</dl>
<pre>bckserv[1-2],dbserv[1-4],wwwserv[1-9]</pre>

<dl> 
<dt><b>Then, you can use wildcards to select particular nodes, as shown below:</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f 'www*'</b></dt> 

</dl>
<pre>wwwserv[1-9]</pre>
 <dl> 
<dt><b>$ nodeset -f 'www*[1-4]'</b></dt> 

</dl>
<pre>wwwserv[1-4]</pre>
 <dl> 
<dt><b>$ nodeset -f '*serv1'</b></dt> 

</dl>
<pre>bckserv1,dbserv1,wwwserv1</pre>
<p>Wildcard masks are resolved prior to extended patterns, but each mask is evaluated as a whole node set operand. In the example below, we select all nodes matching <b>*serv*</b> before removing all nodes matching <b>www*</b>:</p> <dl> 
<dt><b>$ nodeset -f '*serv*!www*'</b></dt> 

</dl>
<pre>bckserv[1-2],dbserv[1-4]</pre>

<h2>EXIT STATUS</h2>
<p>An exit status of zero indicates success of the <b>nodeset</b> command. A non-zero exit status indicates failure.</p> <h2>EXAMPLES</h2> <dl> 
<dt><b>Getting the node count</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -c node[0-7,32-159]</b></dt> 

</dl>
<pre>136</pre>
 <dl> 
<dt><b>$ nodeset -c node[0-7,32-159] node[160-163]</b></dt> 

</dl>
<pre>140</pre>
 <dl> 
<dt><b>$ nodeset -c dc[1-2]n[100-199]</b></dt> 

</dl>
<pre>200</pre>
 <dl> 
<dt><b>$ nodeset -c @login</b></dt> 

</dl>
<pre>4</pre>

<dl> 
<dt><b>Folding nodesets</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[0-7,32-159] node[160-163]</b></dt> 

</dl>
<pre>node[0-7,32-163]</pre>
 <dl> 
<dt><b>$ echo node3 node6 node1 node2 node7 node5 | nodeset -f</b></dt> 

</dl>
<pre>node[1-3,5-7]</pre>
 <dl> 
<dt><b>$ nodeset -f dc1n2 dc2n2 dc1n1 dc2n1</b></dt> 

</dl>
<pre>dc[1-2]n[1-2]</pre>
 <dl> 
<dt><b>$ nodeset --axis=1 -f dc1n2 dc2n2 dc1n1 dc2n1</b></dt> 

</dl>
<pre>dc[1-2]n1,dc[1-2]n2</pre>

<dl> 
<dt><b>Expanding nodesets</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -e node[160-163]</b></dt> 

</dl>
<pre>node160 node161 node162 node163</pre>
 <dl> 
<dt><b>$ echo 'dc[1-2]n[2-6/2]' | nodeset -e</b></dt> 

</dl>
<pre>dc1n2 dc1n4 dc1n6 dc2n2 dc2n4 dc2n6</pre>

<dl> 
<dt><b>Excluding nodes from nodeset</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[32-159] -x node33</b></dt> 

</dl>
<pre>node[32,34-159]</pre>

<dl> 
<dt><b>Computing nodesets intersection</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[32-159] -i node[0-7,20-21,32,156-159]</b></dt> 

</dl>
<pre>node[32,156-159]</pre>

<dl> 
<dt><b>Computing nodesets symmetric difference (xor)</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[33-159] --xor node[32-33,156-159]</b></dt> 

</dl>
<pre>node[32,34-155]</pre>

<dl> 
<dt><b>Splitting nodes into several nodesets (expanding results)</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset --split=3 -e node[1-9]</b></dt> 

</dl>
<pre>node1 node2 node3
node4 node5 node6
node7 node8 node9</pre>

<dl> 
<dt><b>Splitting non-contiguous nodesets (folding results)</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset --contiguous -f node2 node3 node4 node8 node9</b></dt> 

</dl>
<pre>node[2-4]
node[8-9]</pre>
 <dl> 
<dt><b>$ nodeset --contiguous -f dc[1,3]n[1-2,4-5]</b></dt> 

</dl>
<pre>dc1n[1-2]
dc1n[4-5]
dc3n[1-2]
dc3n[4-5]</pre>
<h2>HISTORY</h2>
<p>Command syntax has been changed since <b>nodeset</b> command available with ClusterShell v1.1. Operations, like <i>--intersection</i> or <i>-x</i>, are now specified between nodesets in the command line.</p> <dl> 
<dt><b>ClusterShell v1.1:</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f -x node[3,5-6,9] node[1-9]</b></dt> 

</dl>
<pre>node[1-2,4,7-8]</pre>

<dl> 
<dt><b>ClusterShell v1.2+:</b></dt> 

</dl> <dl> 
<dt><b>$ nodeset -f node[1-9] -x node[3,5-6,9]</b></dt> 

</dl>
<pre>node[1-2,4,7-8]</pre>
<p><b>cluset</b> was added in 1.7.3 to avoid a conflict with xCAT's <b>nodeset</b> command and also to conform with ClusterShell's &quot;clu*&quot; command nomenclature.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-clubak/">clubak</a></b>(1), <b><a href="/docs/linux/man/1-cluset/">cluset</a></b>(1), <b><a href="/docs/linux/man/1-clush/">clush</a></b>(1), <b><a href="/docs/linux/man/5-groups-conf/">groups.conf</a></b>(5).</p>
<p><i>https://clustershell.readthedocs.io/</i></p> <h2>BUG REPORTS</h2> <dl> 
<dt><b>Use the following URL to submit a bug report or feedback:</b></dt> 
<dd><i>https://github.com/clustershell/clustershell/issues</i></dd>
</dl><h2>AUTHOR</h2>
<p>Stephane Thiell</p> <h2>COPYRIGHT</h2>
<p>GNU Lesser General Public License version 2.1 or later (LGPLv2.1+)</p>
