---
title: "sge_types(5)"
name: "sge_types"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_types/"
description: "sge_types – Grid Engine type descriptions"
---

<p>sge_types – Grid Engine type descriptions</p> <h2>DESCRIPTION</h2>
<p>The Grid Engine user interface consists of several programs and files. Some command-line switches and several file attributes are types. The syntax for these types is explained in this page.</p> <h2>OBJECT TYPES</h2>
<p>These types are used for defining Grid Engine configuration:</p> <h3><b>object_name</b></h3>
<p>An object name is a sequence of up to 512 ASCII printing characters except SPACE, &quot;/&quot;, &quot;:&quot;, &quot;´&quot;, &quot;\&quot;, &quot;[&quot;, &quot;]&quot;, &quot;{&quot;, &quot;}&quot;, &quot;|&quot;, &quot;(&quot;, &quot;)&quot;, &quot;@&quot;, &quot;%&quot;, &quot;,&quot; or the '&quot;' character itself.</p> <h3><b>calendar_name</b></h3>
<p>A calendar name is the name of a Grid Engine calendar described in <i><a href="/docs/linux/man/5-calendar_conf/">calendar_conf</a></i>(5).</p>
<pre><i>calendar_name</i> := <i>object_name</i></pre> <h3><b>ckpt_name</b></h3>
<p>A &quot;ckpt_name&quot; is the name of a Grid Engine checkpointing interface described in <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5).</p>
<pre><i>ckpt_name</i> := <i>object_name</i></pre> <h3><b>complex_name</b></h3>
<p>A complex name is the name of a Grid Engine resource attribute described in <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5).</p>
<pre><i>complex_name</i> := <i>object_name</i></pre> <h3><b>host_identifier</b></h3>
<p>A host identifier can be either a host name or a host group name.</p>
<pre><i>host_identifier</i> := <i>host_name</i> | <i>hostgroup_name</i></pre> <h3><b>hostgroup_name</b></h3>
<p>A host group name is the name of a Grid Engine host group described in <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5). Note, to allow host group names to be distinguished easily from host names, a &quot;@&quot; prefix is used.</p>
<pre><i>hostgroup_name</i> := @<i>object_name</i></pre> <h3><b>host_name</b></h3>
<p>A host name is the official name of a host node. Host names with a domain specification such as &quot;gridmaster.sun.com&quot; are called fully-qualified host names, whereas host names like &quot;gridmaster&quot; are called short host names. Note that the install time parameters <b>default_domain</b> and <b>ignore_fqdn</b> (see <i><a href="/docs/linux/man/5-bootstrap/">bootstrap</a></i>(5)) affect how Grid Engine deals with host names in general.</p>
<p>The following host names are generally invalid or reserved: <b>global</b>, <b>template</b>, <b>all</b>, <b>default</b>, <b>unknown</b>, <b>none</b>. However, it may sometimes be useful to define a dummy host name of <b>global</b> for convenient use of <i><a href="/docs/linux/man/1-qhost/">qhost</a></i>(1). <br/>
</p> <h3><b>jsv_url</b></h3>
<p>The <b>jsv_url</b> has following format:</p>
<p><i>jsv_url</i> := <i>jsv_client_url</i> | <i>jsv_server_url</i></p>
<p><i>jsv_server_url</i> := [ <i>type</i> '<b>:</b>' ] [ <i>user</i> '<b>@</b>' ] <i>path</i></p>
<p><i>jsv_client_url</i> := [ <i>type</i> '<b>:</b>' ] <i>path</i></p>
<p><i>type</i> := '<b>script</b>'</p>
<p>At the moment only the <i>type</i> <b>script</b> is allowed. This means that <i>path</i> is either the path to a script or to a binary application which will be used to instantiate a JSV process. The <i>type</i> is optional until other <i>types</i> are supported by Grid Engine.</p>
<p>Specifying a <i>user</i> is only allowed for server JSVs. Client JSVs will automatically be started as the submit user, and server JSVs as the admin user if not otherwise specified.</p>
<p>The <i>path</i> has always to be the absolute path to a binary or application.</p> <h3><b>memory_specifier</b></h3>
<p>Memory specifiers are positive decimal, hexadecimal or octal integer constants which may be followed by a multiplier letter. Valid multiplier letters are <b>k</b>, <b>K</b>, <b>m</b>, <b>M</b>, <b>g</b>, <b>G</b>, <b>t</b>, and <b>T</b>, where <b>k</b> means multiply the value by 1000, <b>K</b> multiply by 1024, <b>m</b> multiply by 1000×1000, <b>M</b> multiply by 1024×1024, <b>g</b> multiply by 1000×1000×1000, <b>G</b> multiply by 1024×1024×1024, <b>t</b> multiply by 1000×1000×1000×1000, and <b>T</b> multiply by 1024×1024×1024×1024. If no multiplier is present, the value is just counted in bytes. Whether memory values above the 32-bit limit are representable on 32-bit systems, even for disk space, is system-dependent.</p> <h3><b>pe_name</b></h3>
<p>A PE name is the name of a Grid Engine parallel environment described in <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5).</p>
<pre><i>pe_name</i> := <i>object_name</i></pre> <h3><b>project_name</b></h3>
<p>A project name is the name of a Grid Engine project described in <i><a href="/docs/linux/man/5-project/">project</a></i>(5).</p>
<pre><i>project_name</i> := <i>object_name</i></pre> <h3><b>queue_name</b></h3>
<p>A queue name is the name of a Grid Engine queue described in <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5).</p>
<pre><i>queue_name </i> := <i>object_name</i></pre> <h3><b>time_specifier</b></h3>
<p>A time specifier either consists of a positive decimal, hexadecimal or octal integer constant, in which case the value is interpreted to be in seconds, or is built from 3 decimal integer numbers separated by colon signs, where the first number counts the hours, the second the minutes and the third the seconds. If a number would be zero it can be left out but the separating colon must remain (e.g. <b>1:0:1</b> = <b>1::1</b> means 1 hour and 1 second).</p> <h3><b>user_name</b></h3>
<p>A user name can be the name of a <i><a href="/docs/linux/man/1-login/">login</a></i>(1) user or of the Grid Engine user object described in <i><a href="/docs/linux/man/5-user/">user</a></i>(5).</p>
<pre><i>user_name</i> := <i>object_name</i></pre> <h3><b>userset_name</b></h3>
<p>A user set name is the name of a Grid Engine access list or department described in <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5).</p>
<pre><i>userset_name</i> := <i>object_name</i></pre> <h3><b>date_time</b></h3>
<p>A <i>date_time</i> value must conform to [[<i>CC</i>]<i>YY</i>]<i>MMDDhhmm</i>[<b>.</b><i>SS</i>], where:</p>
 <pre><i>CC</i>	denotes the century in 2 digits.
<i>YY</i>	denotes the year in 2 digits.
<i>MM</i>	denotes the month in 2 digits.
<i>DD</i>	denotes the day in 2 digits.
<i>hh</i>	denotes the hour in 2 digits.
<i>mm</i>	denotes the minute in 2 digits.
<i>ss</i>	denotes the seconds in 2 digits (default 00).</pre>
<p>If any of the optional date fields are omitted, the corresponding value of the current date is assumed. If <i>CC</i> is not specified, a <i>YY</i> of &lt;70 means 20<i>YY</i>. <br/> Use of this option may cause unexpected results if the clocks of the hosts in the Grid Engine pool are out of sync. Also, the proper behavior of this option very much depends on the correct setting of the appropriate timezone, e.g. in the TZ environment variable (see <i><a href="/docs/linux/man/1-date/">date</a></i>(1) for details), when the Grid Engine daemons <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) and <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) are invoked.</p> <h3><b>time</b></h3>
<p>A <i>time</i> value must conform to <i>hh</i><b>:</b><i>mm</i><b>:</b><i>ss</i>, or <i>seconds</i> where:</p>
 <pre><i>hh</i>	denotes the hour in 2 digits.
<i>mm</i>	denotes the minute in 2 digits.
<i>ss</i>	denotes the seconds in 2 digits (default 00).
<i>seconds</i>	is a number of seconds (used for duration values)</pre> <h3><b>name</b></h3>
<p>A <i>name</i> is an arbitrary string of ASCII printing characters, but may not contain &quot;/&quot;, &quot;:&quot;, &quot;@&quot;, &quot;\&quot;, &quot;*&quot;, or &quot;?&quot;.</p> <h3><b>account_name</b></h3>
<p>Identifies the account to which the resource consumption of a job should be charged.</p>
<pre><i>account_name</i> := <i>name</i></pre> <h3><b>job_name</b></h3>
<p>A job name is a <i>name</i> as above, with the restriction that it cannot start with a digit (to avoid ambiguity with a job number in some contexts).</p> <h3><b>ar_name</b></h3>
<p>An advance reservation name is a <i>name</i> as above, with the restriction that it cannot start with a digit (to avoid ambiguity with an AR number in some contexts).</p> <h2>MATCHING TYPES</h2>
<p>These types are used for matching Grid Engine configuration:</p> <h3><b>expression</b></h3>
<p>A wildcard expression is a regular boolean expression that consists of one or more <i>pattern</i>s joined by boolean operators. When a wildcard expression is used, the following definition applies:</p>

<pre>expression	= [&quot;!&quot;] [&quot;(&quot;] valExp [&quot;)&quot;] [ AND_OR expression ]*
valExp	= pattern | expression
AND_OR	= &quot;&amp;&quot; | &quot;|&quot;</pre><p>where:</p>
<pre>&quot;!&quot;	not operator: negate the following pattern or expression
&quot;&amp;&quot;	and operator: logically and with the following expression
&quot;|&quot;	or operator: logically or with the following expression
&quot;(&quot;	open bracket: begin an inner expression.
&quot;)&quot;	close bracket: end an inner expression.
&quot;pattern&quot;	see the <b>pattern</b> definition that follows</pre>
<p>If typed at a shell, the expression itself should be quoted to ensure that it is not expanded by the shell.</p>
<p>e.g.</p> <pre>&quot;(lx*|sol*)&amp;*64*&quot; any string beginning with either &quot;lx&quot; or
                  &quot;sol&quot; and containing &quot;64&quot;
&quot;rh_3*&amp;!rh_3.1&quot;   any string beginning with &quot;rh_3&quot;, except
                  &quot;rh_3.1&quot;</pre> <h3><b>pattern</b></h3>
<p>When patterns are used the following definitions apply:</p>

<pre>&quot;*&quot;	matches any character and any number of characters 
	(between 0 and infinity).
&quot;?&quot;	matches any single character.
&quot;.&quot;	is the character &quot;.&quot;. It has no other meaning.
&quot;\&quot;	escape character, making the following character match literally;
	 &quot;\\&quot; matches &quot;\&quot;, &quot;\*&quot; matches &quot;*&quot;, &quot;\?&quot; matches &quot;?&quot;.
&quot;[...]&quot;	specifies an array or a range of allowed 
	characters for one character at a specific position.
        Character ranges may be specified using the a-z notation.
        The caret symbol (<b>^</b>) is <i>not</i> interpreted as a logical
        not; it is interpreted literally.</pre>
<p>For more details please see <i>fnmatch</i>(5), <i><a href="/docs/linux/man/7-glob/">glob</a></i>(7).</p>
<p>A pattern on a shell command line should normally be quoted to avoid it being interpreted by the shell as a file match.</p> <h3><b>range</b></h3>
<p>The task range specifier has the form</p>
<p><i>n</i>[<i><b>-</b>m</i>[<i><b>:</b>s</i>]][<i><b>,</b>n</i>[<i><b>-</b>m</i>[<i><b>:</b>s</i>]]<i><b>,</b></i>...] or <i>n</i>[<i><b>-</b>m</i>[<i><b>:</b>s</i>]][ <i>n</i>[<i><b>-</b>m</i>[<i><b>:</b>s</i>]]<i> </i>...]</p>
<p>and thus consists of a comma- or blank-separated list of range specifiers <i>n</i>[<i><b>-</b>m</i>[<i><b>:</b>s</i>]]. The ranges are concatenated to the complete task id range. Each range may be a single number, a simple range of the form <i>n</i><b>-</b><i>m</i>, or a range with a step size.</p> <h3><b>wc_ar</b></h3>
<p>The wildcard advance reservation (AR) specification is a placeholder for AR ids and AR names including AR name patterns. An AR id always references one AR, while the name and pattern might reference multiple ARs.</p>
<p><i>wc_ar</i> := <i>ar_id</i> | <i>ar_name</i> | <i>pattern</i></p> <h3><b>wc_ar_list</b></h3>
<p>The wildcard advance reservation (AR) list specification allows referencing multiple ARs with one command.</p>
<p><i>wc_ar_list</i> := <i>wc_ar</i>[<b>,</b> <i>wc_ar</i> <b>,</b> ...]</p> <h3><b>wc_host</b></h3>
<p>A wildcard host specification (<i>wc_host</i>) is a wildcard expression which might match one or more hosts used in the cluster. The first character of that string never begins with an at-character ('@'), even if the expression begins with a wildcard character.</p>

<pre>e.g.</pre> <pre>*	all hosts
a*	all host beginning with an 'a'	</pre> <h3><b>wc_hostgroup</b></h3>
<p>A wildcard hostgroup specification (<i>wc_hostgroup</i>) is a wildcard expression which might match one or more hostgroups. The first character of that string is always an at-character ('@').</p>
<p>More information concerning hostgroups can be found in <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5)</p>

<pre>e.g.</pre> <pre>@*	all hostgroups in the cluster
@solaris	the @solaris hostgroup</pre> <h3><b>wc_job</b></h3>
<p>The wildcard job specification is a placeholder for job ids, and job names including job name patterns. A job id always references one job, while the name and pattern might reference multiple jobs.</p>
<p><i>wc_job</i> := <i>job-id</i> | <i>job_name</i> | <i>pattern</i></p> <h3><b>wc_job_range</b></h3>
<p>The wildcard job range specification allows referencing specific array tasks for one or multiple jobs. The job is referenced via <i>wc_job</i> and in addition gets a range specifier for the array tasks.</p>
<p><i>wc_job_range</i> := <i>wc_job</i> [<b>-t</b> <i>range</i>]</p>
<p>If present, the <i>task_range</i> restricts the effect of the <i>qalter</i> etc. operation to the array job task range specified as a suffix to the job id. (See the <b>-t</b> option to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1) for further details on array jobs.)</p> <h3><b>wc_job_list</b></h3>
<p>The wildcard job list specification allows referencing multiple jobs with one command.</p>
<p><i>wc_job_list</i> := <i>wc_job</i>[<b>,</b> <i>wc_job</i>, ...]</p> <h3><b>wc_job_range_list</b></h3>
<p>The wildcard job range list (<i>wc_job_range_list</i>) allows referencing multiple job ranges with one command. one of the following forms:</p>
<p><i>wc_job_range_list</i> := <i>wc_job_range</i>[<b>,</b><i>wc_job_range</i>...]</p> <h3><b>wc_qdomain</b></h3>
<p><i>wc_qdomain</i> := <i>wc_cqueue</i> &quot;@&quot; <i>wc_hostgroup</i></p>
<p>A wildcard expression queue domain specification (<i>wc_qdomain</i>) starts with a wildcard expression cluster queue name (<i>wc_cqueue</i>) followed by an at-character '@' and a wildcard expression hostgroup specification (<i>wc_hostgroup</i>).</p>
<p>A <i>wc_qdomain</i> is used to address a group of queue instances. All queue instances residing on a host which is part of matching hostgroups will be addressed. Please note, that <i>wc_hostgroup</i> always begins with an at-character.</p>

<pre>e.g.</pre> <pre>*@@*	all queue instances whose underlying
	host is part of at least one hostgroup
a*@@e*	all queue instances beginning with a whose underlying
	host is part of at least one hostgroup beginning with e
*@@solaris	all queue instances on hosts in
	the @solaris hostgroup</pre> <h3><b>wc_cqueue</b></h3>
<p>A wildcard expression cluster queue specification (<i>wc_cqueue</i>) is a wildcard expression which might match one or more cluster queues used in the cluster. That string never contains an at-character ('@'), even if the expression begins with a wildcard character.</p>

<pre>e.g.</pre> <pre>*	all cluster queues
a*	all cluster queues beginning with an 'a'
a*&amp;!adam	all cluster queues beginning with an 'a', but not adam</pre> <h3><b>wc_qinstance</b></h3>
<p><i>wc_qinstance</i> := <i>wc_cqueue</i> &quot;@&quot; <i>wc_host</i></p>
<p>A wildcard expression queue instance specification (<i>wc_qinstance</i>) starts with a wildcard expression cluster queue name (<i>wc_cqueue</i>) followed by an at-character '@' and a wildcard expression hostname (<i>wc_host</i>).</p>
<p><i>wc_qinstance</i> expressions are used to address a group of queue instances whose underlying hostname matches the given expression. Please note that the first character of <i>wc_host</i> never matches the at-character '@'.</p>

<pre>e.g.</pre> <pre>*@*	all queue instances in the cluster
*@b*	all queue instances whose 
	hostname begins with a 'b'
*@b*|c*	all queue instances whose 
	hostname begins with a 'b' or 'c'</pre> <h3><b>wc_queue</b></h3>
<p><i>wc_queue</i> := <i>wc_cqueue</i> | <i>wc_qdomain</i> | <i>wc_qinstance</i></p>
<p>A wildcard queue expression (<i>wc_queue</i>) might either be a wildcard expression, cluster queue specification (<i>wc_cqueue</i>), a wildcard expression queue domain specification (<i>wc_qdomain</i>), or a wildcard expression queue instance specification (<i>wc_qinstance</i>).</p>

<pre>e.g.</pre> <pre>big_*1	cluster queues which begin with 
	&quot;big_&quot; and end with &quot;1&quot; 
big_*&amp;!*1	cluster queues which begin with 
	&quot;big_&quot;, but do not end with &quot;1&quot;
*@fangorn	all qinstances residing on host 
	fangorn</pre> <h3><b>wc_queue_list</b></h3>
<p><i>wc_queue_list</i> := <i>wc_queue</i> [&quot;,&quot; <i>wc_queue</i> &quot;,&quot; ...]</p>
<p>Comma-separated list of <i>wc_queue</i> elements.</p>
<p>e.g.</p>
<p>big, medium_*@@sol*, *@fangorn.sun.com</p> <h3><b>wc_user</b></h3>
<p>A wildcard user name pattern is either a wildcard user name specification or a full user name.</p>
<p><i>wc_user</i> := <i>user_name</i> | <i>pattern</i></p> <h3><b>wc_user_list</b></h3>
<p>A list of user names.</p>
<p><i>wc_user_list</i> := <i>wc_user</i>[<b>,</b><i>wc_user</i><b>,</b>...]</p> <h3><b>wc_project</b></h3>
<p>A wildcard project name pattern is either a wildcard project name specification or a full project name.</p>
<p><i>wc_project</i> := <i>project</i><b> | </b><i>pattern</i><b></b></p> <h3><b>wc_pe_name</b></h3>
<p>A wildcard parallel environment name pattern is either a wildcard PE name specification or a full PE name.</p>
<p><i>wc_pe_name</i> := <i>pe_name</i> | <i>pattern</i></p> <h3><b>parallel_env</b></h3>
<p>The <b>parallel_env</b> specification has the format</p>
<p><i>wc_pe_name</i> <i>n</i>[<b>-</b>[<i>m</i>]]|[<b>-</b>]<i>m</i>,...</p>
<p>specifying a parallel programming environment (PE) to select for a submitted job or an AR. The range descriptor following the wildcard PE name specifies the number of slots to allocate, which is usually equivalent to the total number of parallel processes to be run (for simple distributed memory jobs) or the number of threads (for shared memory or mixed distributed/threaded jobs), as implied by the PE definition. Grid Engine will allocate the appropriate resources, as available. <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5) contains information about the definition of PEs.</p>
<p>You can specify a PE name which uses wildcards. Thus the request &quot;mpi*&quot; will match any parallel environment with a name starting with the string &quot;mpi&quot;. In the case of multiple parallel environments whose names match a name string, when it is required to select one the one with the most available slots is chosen.</p>
<p>The range specification is a list of range expressions of the form &quot;<i>n</i><b>-</b><i>m</i>&quot;, where <i>n</i> and <i>m</i> are positive, non-zero integers. The form &quot;<i>n</i>&quot; is equivalent to &quot;<i>n</i><b>-</b><i>n</i>&quot;. The form &quot;<b>-</b><i>m</i>&quot; is equivalent to &quot;<b>1-</b><i>m</i>&quot;. The form &quot;<i>n</i><b>-</b>&quot; is equivalent to &quot;<i>n</i><b>-</b>infinity&quot;. The range specification is processed as follows: The largest number of queues requested is checked first. If enough queues meeting the specified attribute list are available, all are reserved. If not, the next smaller number of queues is checked, and so forth.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-qacct/">qacct</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qquota/">qquota</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/1-qrsub/">qrsub</a></i>(1)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
