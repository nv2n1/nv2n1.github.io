---

title: "qquota(1)"
name: "qquota"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qquota/"
description: "qquota – shows current usage of Grid Engine resource quotas"
---

<p>qquota – shows current usage of Grid Engine resource quotas</p> <h2>SYNTAX</h2>
<p><b>qquota</b> [ <b>-h wc_host|wc_hostgroup,...</b> ] [ <b>-help</b> ] [ <b>-l resource_name,...</b> ] [ <b>-u wc_user,...</b> ] [ <b>-P wc_project,...</b> ] [ <b>-pe wc_pe_name,...</b> ] [ <b>-q wc_cqueue,...</b> ] [ <b>-xml</b> ]</p> <h2>DESCRIPTION</h2>
<p><i>qquota</i> shows the current Grid Engine resource quota sets. Only resource quota sets with a positive usage count or a static limit are printed, as described in OUTPUT FORMATS below.</p>
<p>Selection options allow you to filter for specific hosts, cluster queues, projects, parallel environments (pe), resources or users. Without any option <i>qquota</i> will display a list of all resource quota sets for the calling user.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h wc_host|wc_hostgroup,...</b></dt> 
<dd><i>Display only resource quota sets that match the hosts</i> in the given wildcard host or hostgroup list. The definition of <b>wc_host</b> and <b>wc_hostgroup</b> is in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd> 
<dt><b>-l resource_name,...</b></dt> 
<dd>Display only resource quota sets matching the resources in the given resource list.</dd> 
<dt><b>-u wc_user,...</b></dt> 
<dd>Display only resource quota sets matching the users in the given wildcard user list. The definition of <b>wc_user</b> is in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-P wc_project,...</b></dt> 
<dd>Display only resource quota sets matching the projects in the given wildcard project list. The definition of <b>wc_project</b> is in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-pe wc_pe_name,...</b></dt> 
<dd>Display only resource quota sets matching the parallel environments (pe) in the given wildcard pe list. The definition of <b>wc_pe_name</b> is in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-q wc_cqueue,...</b></dt> 
<dd>Display only resource quota sets matching the queues in the given wildcard cluster queue list. The definition of <b>wc_cqueue</b> is in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-xml </b></dt> 
<dd>This option can be used with all other options, and changes the output to XML. The schema used is referenced in the XML output. The output is printed to stdout.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>A line is printed for every resource quota with a positive usage count or static resource. The line consists of</p>
<ul> <li>the resource quota - rule set name/rule name or number of rule in ruleset</li> <li>the limit - resource name, the number of used and available entities of that resource</li> <li>the effective resource quota set filter</li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qquota</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition, the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/sge_qquota</i>
	cluster qquota default options
<i>$HOME/.sge_qquota</i>	
	user qquota default options</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1), <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
