---

title: "qrdel(1)"
name: "qrdel"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrdel/"
description: "qrdel – delete Grid Engine Advance Reservations (AR)"
---

<p>qrdel – delete Grid Engine Advance Reservations (AR)</p> <h2>SYNTAX</h2>
<p><b>qrdel</b> [<b>-f</b>] [<b>-help</b>] [<b>-u</b> <i>wc_user_list</i>] <i>wc_ar_list</i></p> <h2>DESCRIPTION</h2>
<p><i>Qrdel</i> provides a means for a user/operator/manager to delete one or more Advance Reservations (AR) referenced by numeric id or name. A manager/operator can delete ARs belonging to any user, while regular users can only delete their own ARs. If a manager wants to delete another user's AR, the manager can specify the AR id. By default, &quot;qrdel wc_ar_name&quot; will delete only the ARs belonging to that user. A manager is able to delete another user's AR via &quot;-u wc_user_list&quot;. Jobs referring to an AR tagged for deletion will also be removed. Only if all jobs referring to an AR are removed from the Grid Engine database will the AR also be removed. <i>Qrdel</i> deletes ARs in the order in which the AR identifiers are presented. Find additional information concerning <i>wc_user_list</i> and <i>wc_ar_list</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force action. The AR and the jobs using the AR are deleted from the Grid Engine queuing system even if the <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) controlling the AR jobs does not respond to the delete request sent by the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). <br/> Users who have with neither Grid Engine manager nor operator status can only use the <b>-f</b> option for their own ARs.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a list of all options.</dd> 
<dt><b>-u wc_user_list</b></dt> 
<dd>Deletes only those ARs which were submitted by users specified in the list of usernames. For managers, it is possible to use <b>qrdel -u &quot;*&quot;</b> to delete all ARs for all users. To delete a specific AR for a user, a manager has to specify the user and the AR id. If no AR is specified, all ARs belonging to that user are deleted.</dd> 
<dt><b>wc_ar_list</b></dt> 
<dd>A list of ARs that should be deleted (either numeric or names assigned with <b>qrsub -N</b>).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qrdel</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a service map entry for the service &quot;sge_qmaster&quot; instead of defining the port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qrstat/">qrstat</a></i>(1), <i><a href="/docs/linux/man/1-qrsub/">qrsub</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
