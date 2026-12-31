---

title: "nodeattr(1)"
name: "nodeattr"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodeattr/"
description: "nodeattr – query genders file"
---

<p>nodeattr – query genders file</p> <h2>SYNOPSIS</h2>
<pre><code>nodeattr [-f genders] [-q | -c | -n | -s] [-X exclude_query] query
nodeattr [-f genders] [-q | -c | -n | -s] -A
nodeattr [-f genders] [-v] [node] attr[=val]
nodeattr [-f genders] -Q [node] query
nodeattr [-f genders] -V [-U] attr
nodeattr [-f genders] -l [node]
nodeattr [-f genders] -k
nodeattr [-f genders] -d genders
nodeattr [-f genders] --expand
nodeattr [-f genders] --compress
nodeattr [-f genders] --compress-hosts</code></pre><h2>DESCRIPTION</h2>
<p>When invoked with the <i>-q</i> , <i>-c</i> , <i>-n</i> , or <i>-s</i> arguments, <b>nodeattr</b> reads the genders file and outputs a list of nodes that match the specified query. The nodes are listed in hostlist format, comma separated lists, newline separated lists, or space separated lists respectively. The <i>-q</i> form is returned by default. Genders queries will query the genders database for a set of nodes based on the union, intersection, difference, or complement of genders attributes and values. The set operation union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~'). Parentheses may be used to change the order of operations. The <i>-X</i> argument and query can be used to exclude nodes from the resulting output. A query can be replaced with the <i>-A</i> option to cause <b>nodeattr</b> to print all the nodes listed in the genders database.</p>
<p>When called with a node name (optional) and attribute name, <b>nodeattr</b> returns <i>0</i> to the environment if the node has the attribute; else <i>1</i>. If <i>-v</i> is present, the attribute name and any value (see below) is printed on the standard output. If a node name is not specified, the local host is assumed.</p>
<p>When called with the <i>-Q</i> argument, <b>nodeattr</b> will check if the node name (optional) is met by the attribute and value conditions specified in the query. If the conditions are met, <b>nodeattr</b> returns <i>0</i> to the environment; else <i>1</i>. The query format is identical to the format listed above. If a node name is not specified, the local host is assumed.</p>
<p>The <i>-V</i> option causes <b>nodeattr</b> to print all of the values that exist for a particular attribute. Also specifing <i>-U</i> with <i>-V</i> causes <b>nodeattr</b> to print out only unique values for the particular attribute.</p>
<p>The <i>-l</i> option causes <b>nodeattr</b> to print all of the attributes of the specified node or list of nodes. If no node is listed, all attributes in the genders file are listed.</p>
<p>The <i>-k</i> option checks the genders file for parse errors and proper formatting. If errors are found, information about the error will be output to standard error.</p>
<p><b>Nodeattr</b> will always check the default genders file, but a different genders file can be specified with the <i>-f</i> option.</p>
<p>The <i>-d</i> option allows the specified genders database to be compared to the filename indicated by the <i>-f</i> option or the default genders database. The differences contained in the specified database will be output to standard error. Attribute names may optionally appear in the genders file with an equal sign followed by a value. <b>Nodeattr</b> ignores these values except when the <i>-v</i> option requests that the value, if any, be displayed; and when an attribute is specified on the command line with a value, in which case only an attribute with the specified value in the genders file will match.</p>
<p>For <i>--expand</i> <i>--compress</i> <i>--compress-attrs</i> <i>--compress-hosts</i> see HOSTRANGE EXPANSION AND COMPRESSION below.</p> <h2>HOSTRANGE EXPANSION AND COMPRESSION</h2>
<p>The <i>--expand</i> option will take a genders database, expand all hostranges, and output a new genders database. The subsequent database will be identical to the first, but every node will be listed on a separate line. This option may be useful for debugging or determining the difference between databases.</p>
<p>The <i>--compress</i> option is the opposite of the <i>--expand</i> option. It will output a new identical genders database with hostranges of nodes with identical attributes. Depending on the setup of your genders database, the resulting database may be longer or shorter. This option may be useful as a beginning step to compressing an existing genders database.</p>
<p>The <i>--compress-hosts</i> option is similar to the <i>--compress</i> option. With <i>--compress</i> a given attr only appears once. With <i>--compress-hosts</i> a given node only appears once. The <i>--compress-hosts</i> option combines attributes for each node first and then groups nodes with identical attribute sets rather than creating a group of nodes for each attribute and then merging common groups. This is useful for identifying &quot;different&quot; nodes. For example:</p>
<p>for the genders file: <br/> cluster[1-20] attr1,attr2 <br/> cluster10 attr3 <br/> cluster20 attr3 <br/> cluster[2,5,10] attr4 <br/> cluster[7,20] attr5</p>
<p>The <b>nodeattr</b> --compress command produces: <br/> cluster[2,5,10] attr4 <br/> cluster[10,20] attr3 <br/> cluster[7,20] attr5 <br/> cluster[1-20] attr1,attr2</p>
<p>Where <b>nodeattr</b> --compress-hosts produces: <br/> cluster[1,3-4,6,8-9,11-19] attr1,attr2 <br/> cluster[2,5] attr1,attr2,attr4 <br/> cluster10 attr1,attr2,attr3,attr4 <br/> cluster20 attr1,attr2,attr3,attr5 <br/> cluster7 attr1,attr2,attr5</p>
<p>In the <i>--compress</i> output, cluster7 appears in the third and fourth lines because it is a member of ranges with attr1,attr2 and ranges with attr5. In the <i>--compress-hosts</i> output, cluster7 appears on a new line because there are no other nodes with the same combination of attributes.</p>
<p>The <i>--compress-attrs</i> option is identical to <i>--compress</i> . It was added for consistency when <i>--compress-hosts</i> was added.</p> <h2>EXAMPLES</h2>
<p>Retrieve a comma separated list of all login nodes:</p>
<dl> 
 
<dd>nodeattr -c login</dd>
</dl>
<p>Retrieve a hostlist formatted list of all login nodes:</p>
<dl> 
 
<dd>nodeattr -q login</dd>
</dl>
<p>Retrieve a comma separated list of nodes with 4 cpus:</p>
<dl> 
 
<dd>nodeattr -c cpus=4</dd>
</dl>
<p>Retrieve a comma separated list of all login and management nodes:</p>
<dl> 
 
<dd>nodeattr -c &quot;login||mgmt&quot;</dd>
</dl>
<p>Retrieve a comma separated list of all login nodes with 4 cpus:</p>
<dl> 
 
<dd>nodeattr -c &quot;login&amp;&amp;cpus=4&quot;</dd>
</dl>
<p>Retrieve a comma separated list of all nodes that are not login or management nodes:</p>
<dl> 
 
<dd>nodeattr -c &quot;~(login||mgmt)&quot;</dd>
</dl>
<p>To use nodeattr with pdsh to run a command on all fddi nodes:</p>
<dl> 
 
<dd>pdsh -w`nodeattr -c fddi` command</dd>
</dl>
<p>To use nodeattr in a ksh script to collect a list of users on login nodes:</p>
<dl> 
 
<dd>for i in `nodeattr -n login`; do rsh $i who; done</dd>
</dl>
<p>To verify whether or not this node is a head node:</p>
<dl> 
 
<dd>nodeattr head &amp;&amp; echo yes</dd>
</dl>
<p>To verify whether or not this node is a head node and ntpserver:</p>
<dl> 
 
<dd>nodeattr -Q &quot;head&amp;&amp;ntpserver&quot; &amp;&amp; echo yes</dd>
</dl> <h2>FILES</h2>
<p>/etc/genders</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libgenders/">libgenders</a>(3)</p>
