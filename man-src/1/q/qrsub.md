---

title: "qrsub(1)"
name: "qrsub"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrsub/"
description: "qrsub – Submit an Advance Reservation (AR) to Grid Engine."
---

<p>qrsub – Submit an Advance Reservation (AR) to Grid Engine.</p> <h2>SYNTAX</h2>
<p><b>qrsub</b> [<b>-a</b> <i>date_time</i>] [<b>-A</b> <i>account_string</i>] [<b>-ckpt</b> <i>ckpt_name</i>] [<b>-d</b> <i>time</i>] [<b>-e</b> <i>date_time</i>] [<b>-he</b> <i>yes</i>|<i>no</i>] [<b>-help</b>] [<b>-l</b> <i>resource_list</i>] [<b>-now</b>] [<b>-M</b> <i>user</i>[@<i>host</i>],...] [<b>-N</b> <i>ar_name</i>] [<b>-w</b> <i>e|v</i>] [<b>-pe</b> <i>pe_name slot_range</i>] [<b>-q</b> <i>wc_queue_list</i>] [<b>-u</b> <i>wc_user_list</i>]</p> <h2>DESCRIPTION</h2>
<p><i>Qrsub</i> provides a means for operators, managers or users referenced in the ACL (see <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5)) &quot;<b>arusers</b>&quot; to create an Advance Reservation (AR) in the Grid Engine queuing system. ARs allow reserving particular consumable resources for future use. These reserved resources are only available for jobs requesting the AR, and the scheduler ensures the availability of the resources when the start time is reached. Jobs requesting the AR can only use the reserved consumable resources.</p>
<p>During AR submit time the Grid Engine queuing system selects the best suited queues for the AR request and then reserves the desired amount of resources. For a reservation, all queues that are not in orphaned state are considered as suited. Only if the AR request can be fulfilled will the AR be granted.</p>
<p>ARs will be deleted either automatically when the end time is reached, or manually using <i><a href="/docs/linux/man/1-qrdel/">qrdel</a></i>(1). In both cases, first all jobs requesting the AR will be removed and then the AR itself. Already granted ARs can be shown with <i><a href="/docs/linux/man/1-qrstat/">qrstat</a></i>(1).</p>
<p>Note: To make AR behavior predictable, it is necessary to have reserved resources available at the time of AR start. This is done by keeping jobs with a unlimited runtime limit separated from ARs, and not considering resources used by such jobs for reservation.</p>
<p>Note: Resource Quotas are not considered for AR queue selection, nor for jobs requesting an AR.</p>
<p>When an AR was successfully added to the Grid Engine queuing system <i>qrsub</i> returns a unique integer ID referring to the the newly created AR. The highest AR ID is 9999999. If the highest ID is reached, a wraparound happens and the next unused ID, starting with 1, will be used.</p>
<p>For <i>qrsub</i>, the administrator and the user may define default request files (analogous to Grid Engine_request for qsub), which can contain any of the possible command line options. <br/> A cluster wide default request file is optional. If such a default request file is used, it must be placed under <br/> $SGE_ROOT/$SGE_CELL/common/sge_ar_request (global defaults file). <br/> A user private default request file is optional. If it is used, it must be placed under <br/> $HOME/.sge_ar_request (user private defaults file).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>date_time</i></dt> 
<dd>Defines the activation (start) date and time of an AR. The option is not mandatory. If omitted, the current date_time is assumed. Either a duration or end <i>date_time</i> must also be specified. For details of the <i>date_time</i> definition please see <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-A</b> <i>account_string</i></dt> 
<dd>Identifies the account to which the resource reservation of the AR should be charged. For &quot;<i>account_string</i>&quot; value details please see the &quot;<b>name</b>&quot; definition in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5). In the absence of this parameter Grid Engine will place the default account string &quot;sge&quot; in the accounting record of the AR.</dd> 
<dt><b>-ckpt</b> <i>ckpt_name</i></dt> 
<dd>Selects the checkpointing environment (see <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5)) the AR jobs may request. Using this option guarantees that only queues providing this checkpoint environment will be reserved.</dd> 
<dt><b>-d</b> <i>date_time</i></dt> 
<dd>Defines the duration of the AR. The use of &quot;<b>-d</b>&quot; is optional if &quot;<b>-e</b> <i>date_time</i>&quot; is requested. For details of the &quot;<i>date_time</i>&quot; definition please see <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-e</b> <i>date_time</i></dt> 
<dd>Defines the end date and time of an AR. The use of &quot;<b>-e date_time</b>&quot; is optional if &quot;<b>-d time</b>&quot; is requested. For details about &quot;<b>date_time</b>&quot; definition please see <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-he y</b>[<b>es</b>]|<b>n</b>[<b>o</b>]</dt> 
<dd>Specifies the behavior when the AR goes into an error state. The AR goes into error state when a reserved host goes into unknown state, a queue error happens, or when a queue is disabled or suspended. <p>A hard error, &quot;<b>-he yes</b>&quot;, means as long as the AR is in error state no jobs using the AR will be scheduled. If soft error, &quot;<b>-he no</b>&quot;, is specified the AR stays usable with the remaining resources. <br/> By default soft error handling is used.</p>  </dd> 
<dt><b>-help</b></dt> 
<dd>Prints a list of all options.</dd> 
<dt><b>-l</b> <i>resource</i><b>=</b><i>value</i><b>,</b>...</dt> 
<dd>Creates an AR in a Grid Engine queue, providing the given resource request list. <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5) describes how a list of available resources and their associated valid value specifiers can be obtained. <br/> There may be multiple <b>-l</b> switches in a single command.</dd> 
<dt><b>-m b</b>|<b>e</b>|<b>a</b>|<b>n</b></dt> 
<dd>Defines or redefines under which circumstances mail is to be sent to the AR owner or to the users defined with the <b>-M</b> option described below. The option arguments have the following meaning:  <pre><b>b</b>     Mail is sent at the beginning of the AR
<b>e</b>     Mail is sent at the end of the AR
<b>a</b>     Mail is sent when the AR goes into error state
<b>n</b>     No mail is sent, default for <i>qrsub</i></pre> </dd> 
<dt><b>-M</b> <i>user</i>[<b>@</b><i>host</i>]<b>,</b>...</dt> 
<dd>Defines or redefines the list of users to which the qmaster sends mail.</dd> 
<dt><b>-masterq</b> <i>wc_queue_list</i></dt> 
<dd>Only meaningful for a parallel AR request together with the -pe option. <p>This option is used to reserve the proper queues to match this request if it would be requested by a qsub. A more detailed description of <i>wc_queue_list</i> can be found in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> </dd> 
<dt><b>-now y</b>[<b>es</b>]|<b>n</b>[<b>o</b>]</dt> 
<dd>This option affects the queue selection for reservation. <br/> With the &quot;<b>-now y</b>&quot; option, only queues with the qtype &quot;INTERACTIVE&quot; assigned will be considered for reservation. &quot;<b>-now n</b>&quot; is the default for <i>qrsub</i>.</dd> 
<dt><b>-N</b> <i>name</i></dt> 
<dd>The name of the AR. The name, if requested, must conform to &quot;<i>name</i>&quot; as defined in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5). Invalid names will be denied at submit time.</dd> 
<dt><b>-w e</b>|<b>v</b></dt> 
<dd>Specifies the validation level applied to the AR request. <p>The specifiers e and v define the following validation modes:</p>  <pre><b>v</b>	verify - does not submit the AR but prints
	an extensive validation report
<b>e</b>	error - rejects request if requirements cannot
	be fulfilled, default for <i>qrsub</i></pre> </dd> 
<dt><b>-pe</b> <i>parallel_env n</i>[<b>-</b>[<i>m</i>]]|[<b>-</b>]<i>m</i>,...</dt> 
<dd>Parallel programming environment (PE) to select for the AR queue reservation. Please see the details of a PE in <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5).</dd> 
<dt><b>-q</b> <i>wc_queue_list</i></dt> 
<dd>Defines or redefines a list of cluster queues, queue domains or queue instances that may be reserved by the AR. Please find a description of <i>wc_queue_list</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5). This parameter has all the properties of a resource request and will be merged with requirements derived from the <b>-l</b> option described above.</dd> 
<dt><b>-u</b> [<i>username</i>|<i></i><b>@</b><i></i><i>access_list</i><i>],...</i></dt> 
<dd>Defines the users allowed to submit jobs requesting the AR. The access is specified by a comma-separated list containing UNIX users or ACLs (see <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5)). An ACL is differentiated from a UNIX user name by prefixing the ACL name with an '@' sign. <br/> By default only the AR owner is allowed to submit jobs requesting the AR. <p>Note: Only queues where all users specified in the list have access are considered for reservation (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)).</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell, <i>qsub</i>, <i>qsh</i>, <i>qlogin</i> or <i>qalter</i> use (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p> <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the TCP port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead of defining the port.</dd>
</dl> <h2>FILES</h2>
<pre><i>$SGE_ROOT/$SGE_CELL/common/sge_ar_request</i>
	global defaults file
<i>$HOME/.sge_ar_request</i>
	user private defaults file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-qrdel/">qrdel</a></i>(1), <i><a href="/docs/linux/man/1-qrstat/">qrstat</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5), <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5), <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
