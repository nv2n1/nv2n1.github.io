---

title: "qhost(1)"
name: "qhost"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qhost/"
description: "qhost – show the status of Grid Engine hosts, queues, jobs"
---

<p>qhost – show the status of Grid Engine hosts, queues, jobs</p> <h2>SYNTAX</h2>
<p><b>qhost</b> [<b>-F</b> [<i>resource_name</i><b>,</b>...]] [<b>-help</b>] [<b>-h</b> <i>host_list</i>] [<b>-j</b>] [<b>-l</b> <i>resource</i>[<b>=</b><i>val</i>]<b>,</b>...] [<b>-ncb</b>] [<b>-u</b> <i>user</i><b>,</b>...] [<b>-xml</b>]</p> <h2>DESCRIPTION</h2>
<p><i>qhost</i> shows the current status of the available Grid Engine hosts, queues and the jobs associated with the queues. Selection options allow you to get information about specific hosts, queues, jobs or users. If multiple selections are done a host is only displayed if all selection criteria for a host are met. Without any options <i>qhost</i> will display a list of all hosts without queue or job information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b> [<i>resource_name</i><b>,</b>...]</dt> 
<dd><i>qhost</i> will present a detailed listing of the current resource availability per host with respect to all resources (if the option argument is omitted) or with respect to those resources contained in the resource_name list. Please refer to the description of the <b>Full Format</b> in section <b>OUTPUT FORMATS</b> below for further detail.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd> 
<dt><b>-h </b><i>host_list</i></dt> 
<dd>Prints a list of all hosts contained in host_list.</dd> 
<dt><b>-j</b></dt> 
<dd>Prints all jobs running on the queues hosted by the shown hosts. This switch calls <b>-q</b> implicitly.</dd> 
<dt><b>-l </b><i>resource</i>[<b>=</b><i>value</i>]<b>,</b>...</dt> 
<dd>Defines the resources to be granted by the hosts which should be included in the host list output. Matching is performed on hosts based on non-mutable resource availability information only. That means load values are always ignored except the so-called static load values listed in <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5). Also consumable utilization is ignored. If there are multiple -l resource requests they will be concatenated by a logical AND: a host needs to match all resources to be displayed.</dd> 
<dt><b>-ncb</b></dt> 
<dd>This command line switch can be used in order to get 6.2u5 compatible output with other <i><a href="/docs/linux/man/1-qhost/">qhost</a></i>(1) command line switches. In that case the output of the corresponding command will suppress information concerning the execution host topology. Note that this option will be removed in the next major version.</dd> 
<dt><b>-q</b></dt> 
<dd>Show information about the queues instances hosted by the displayed hosts.</dd> 
<dt><b>-u </b><i>user</i><b>,</b>...</dt> 
<dd>Display information only on those jobs and queues being associated with the users from the given user list.</dd> 
<dt><b>-xml</b></dt> 
<dd>This option can be used with all other options and changes the output to XML. The used schemas are referenced in the XML output. The output is printed to stdout. <p>If the <b>-xml</b> parameter is combined with <b>-ncb</b> then the XML output will contain 6.2u5 compatible output.</p> </dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>Depending on the presence or absence of the <b>-q</b> or <b>-F</b> and <b>-j</b> option three output formats need to be differentiated.</p> <h3><b>Default Format (without -q, -F and -j)</b></h3>
<p>For each host one line is printed. The output consists of consisting of</p>
<ul> <li>the Hostname</li> <li>the Architecture.</li> <li>the Number of processors.</li> <li>the Load.</li> <li>the Total Memory.</li> <li>the Used Memory.</li> <li>the Total Swapspace.</li> <li>the Used Swapspace.</li>
</ul>
<p>More details can be found in <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5).</p>
<p>If the <b>-q</b> option is supplied, each host status line also contains extra lines for every queue hosted by the host consisting of,</p>
<ul> <li>the queue name,</li> <li>the queue type - one of B(atch), I(nteractive), or a combination thereof,</li> <li>the number of reserved (by advance reservation, not resource reservation), used and, available (according to the queue's <b>slots</b> parameter) job slots,</li> <li>the state of the queue - one of u(nknown), a(larm), A(larm), C(alendar suspended), s(uspended), S(ubordinate), d(isabled), D(isabled), E(rror), (c)configuration ambiguous, (o)rphaned, (P)reempted, or some combinations thereof. See section &quot;Full Format&quot; in <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) for explanation of the status flags.</li>
</ul>
<p>If the <b>-F</b> option was used, resource availability information is printed following the host status line. For each resource (as selected in an option argument to <b>-F</b> or for all resources if the option argument was omitted) a single line is displayed with the following format:</p>
<ul> <li>a one letter specifier indicating whether the current resource availability value was dominated by either <br/> `<b>g</b>' - a cluster global, <br/> `<b>h</b>' - a host total or</li> <li>a second one letter specifier indicating the source for the current resource availability value, being one of <br/> `<b>l</b>' - a load value reported for the resource, <br/> `<b>L</b>' - a load value for the resource after administrator defined load scaling has been applied, <br/> `<b>c</b>' - availability derived from the consumable resources facility (see <i>complexes</i>(5)), <br/> `<b>f</b>' - a fixed availability definition derived from a non-consumable complex attribute or a fixed resource limit.</li> <li>after a colon the name of the resource on which information is displayed.</li> <li>after an equal sign the current resource availability value.</li>
</ul>
<p>The displayed availability values and the sources from which they derive are always the minimum values of all possible combinations. Hence, for example, a line of the form &quot;qf:h_vmem=4G&quot; indicates that a queue currently has a maximum availability in virtual memory of 4 Gigabyte, where this value is a fixed value (e.g. a resource limit in the queue configuration) and it is queue dominated, i.e. the host in total may have more virtual memory available than this, but the queue doesn't allow for more. Contrarily a line &quot;hl:h_vmem=4G&quot; would also indicate an upper bound of 4 Gigabyte virtual memory availability, but the limit would be derived from a load value currently reported for the host. So while the queue might allow for jobs with higher virtual memory requirements, the host on which this particular queue resides currently only has 4 Gigabyte available.</p>
<p>After the queue status line (in case of <b>-j</b>) a single line is printed for each job running currently in this queue. Each job status line contains</p>
<ul> <li>the job ID,</li> <li>the job name,</li> <li>the job owner name,</li> <li>the status of the job - one of t(ransfering), r(unning), R(estarted), s(uspended), S(uspended) or T(hreshold) (see the <b>Reduced Format</b> section for detailed information),</li> <li>the start date and time and the function of the job (MASTER or SLAVE - only meaningful in case of a parallel job) and</li> <li>the priority of the jobs.</li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qhost</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qalter/">qalter</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qhold/">qhold</a></i>(1), <i><a href="/docs/linux/man/1-qmod/">qmod</a></i>(1), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
