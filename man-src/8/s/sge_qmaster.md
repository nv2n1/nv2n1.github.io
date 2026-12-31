---
title: "sge_qmaster(8)"
name: "sge_qmaster"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_qmaster/"
description: "sge_qmaster – Grid Engine master control daemon"
---

<p>sge_qmaster – Grid Engine master control daemon</p> <h2>SYNOPSIS</h2>
<pre><code>sge_qmaster [ -help ]</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_qmaster</i> controls the overall Grid Engine behavior in a cluster.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>sge_qmaster</i> uses (in order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition, the level of detail in which debug information is generated is defined by the defined value.</dd> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, the qmaster will not daemonize.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd> 
<dt><b>SGE_EXECD_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_execd&quot; instead to define that port.</dd> 
<dt><b>SGE_TEST_DELAY_SCHEDULING</b></dt> 
<dd>If set, specifies a delay in (integral seconds) before a scheduling run, for test purposes.</dd> 
<dt><b>SGE_ND</b></dt> 
<dd>If set, don't daemonize the program (for debugging).</dd> 
<dt><b>SGE_ENABLE_COREDUMP</b></dt> 
<dd>If set, enable core dumps on Linux when the admin_user is not root. Linux normally disables core dumps when the daemon has changed uid or gid. Setting SGE_ENABLE_COREDUMP in sge_qmaster's environment defeats that to enable core dumps for debugging if they are otherwise allowed. This is typically not a big hazard with SGE, since most information is exposed in the spool area anyhow. Dumps will appear in the host spool directory. <br/> On Solaris, <i>coreadm</i>(1) may be used to enable such dumps.</dd> 
<dt><b>SGE_QMASTER_PIDFILE</b></dt> 
<dd>Path name of file to which to write the daemon process id at startup (default &quot;qmaster.pid&quot;). Note that this must be writable by the admin user (see <i><a href="/docs/linux/man/5-bootstrap/">bootstrap</a></i>(5)).</dd>
</dl> <h2>RESTRICTIONS</h2>
<p><i>sge_qmaster</i> is usually started from root on the master or shadow master machines of the cluster. If started by a normal user, a master spool directory must be used to which the user has read/write access. In this case only jobs being submitted by that same user are handled correctly by the system.</p> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/configuration</i>
	Grid Engine global configuration
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/local_conf/&lt;host&gt;</i>
	Grid Engine host specific configuration
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/qmaster_args</i>
	<i>sge_qmaster</i> argument file
<i>&lt;sge_root&gt;/&lt;cell&gt;/spool</i>
	Default master spool directory</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/8-sge_shadowd/">sge_shadowd</a></i>(8)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
