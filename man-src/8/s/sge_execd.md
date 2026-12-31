---
title: "sge_execd(8)"
name: "sge_execd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_execd/"
description: "sge_execd, sge_loadsensor – Grid Engine job execution agent and load sensor interface"
---

<p>sge_execd, sge_loadsensor – Grid Engine job execution agent and load sensor interface</p> <h2>SYNOPSIS</h2>
<pre><code>sge_execd [ -help ]</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_execd</i> controls the Grid Engine queues local to the machine on which <i>sge_execd</i> is running and executes/controls the jobs sent from <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) to be run on these queues via <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8) or the <b>shepherd_cmd</b> of <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</p> <h2>OPTIONS</h2> <h3><b>-help</b></h3>
<p>Prints a listing of all options.</p> <h2>LOAD SENSORS</h2>
<p>One of more <b>load sensor</b>s may be configured for <i>sge_execd</i> via the possibilities listed in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5): the global host configuration, the execution-host-specific cluster configuration, the default <i>qloadsensor</i>, or <i>qidle</i> (when <b>USE_QIDLE</b> is set - see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)). The executable path of the load sensor is invoked by <i>sge_execd</i> on a regular basis (governed by <b>load_report_time</b> in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)), and delivers one or multiple load figures for the execution host (e.g. users currently logged in) or the complete cluster (e.g. free disk space on a network wide scratch file system). A load sensor may be a script or a binary executable. In either case its handling of the STDIN and STDOUT streams and its control flow must comply with the following rules. Load sensors are restarted if their modification time changes or they are killed. If they read a configuration file, for instance, killing will be necessary to pick up modifications to it unless the sensor will re-read a modified version.</p> <h3>Load sensor interface</h3>
<p>The load sensor must be written as an infinite loop, waiting at a certain point for input from STDIN. If the string &quot;quit&quot; is read from STDIN, the load sensor should exit. When an end-of-line is read from STDIN, a load data retrieval cycle should start. The load sensor then performs whatever operation is necessary to compute the desired load figures. At the end of the cycle the load sensor writes the result to stdout. The format is as follows:</p>
<ul> <li>A load value report starts with a line containing only either the word &quot;start&quot; or the word &quot;begin&quot;.</li> <li>Individual load values are separated by newlines.</li> <li>Each load value report consists of three parts separated by colons (&quot;:&quot;) and containing no blanks.</li> <li>The first part of a load value information is either the name of the host for which load is reported or the special name &quot;global&quot;.</li> <li>The second part is the symbolic name of the load value as defined in the host or global complex list (see <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5) for details). This must be the full name of the complex, not the shortcut name. If a load value is reported for which no entry in the host or global complex list exists, the reported load value is not used.</li> <li>The third part is the measured load value.</li> <li>A load value report ends with a line with only the word &quot;end&quot;.</li>
</ul>
<p>NB. If the runtime of the language in which the sensor is written buffers the output (e.g. Perl), ensure it is flushed on each iteration.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>sge_execd</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition, the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd> 
<dt><b>SGE_EXECD_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_execd&quot; instead to define that port.</dd> 
<dt><b>SGE_ND</b></dt> 
<dd>If set, don't daemonize the program (for debugging).</dd> 
<dt><b>SGE_ENABLE_COREDUMP</b></dt> 
<dd>If set, enable core dumps on Linux when the admin_user is not root. Linux normally disables core dumps when the daemon has changed uid or gid. Setting SGE_ENABLE_COREDUMP in sge_execd's environment defeats that to enable core dumps for debugging if they are otherwise allowed. This is typically not a big hazard with SGE, since most information is exposed in the spool area anyhow. Dumps will appear in the qmaster spool directory, which need not be world-readable. <br/> On Solaris, <i>coreadm</i>(1) may be used to enable such dumps.</dd> 
<dt><b>SGE_EXECD_PIDFILE</b></dt> 
<dd>Path name of file to which to write the daemon process id at startup (default &quot;execd.pid&quot;). Note that this must be writable by the admin user (see <i><a href="/docs/linux/man/5-bootstrap/">bootstrap</a></i>(5)).</dd>
</dl> <h2>RESTRICTIONS</h2>
<p><i>sge_execd</i> usually is started from root on each machine in the Grid Engine pool. If started by a normal user, a spool directory must be used to which the user has read/write access. In this case only jobs being submitted by that same user are handled correctly by the system.</p> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/configuration</i>
	Grid Engine global configuration
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/local_conf/&lt;host&gt;</i>
	Grid Engine host specific configuration
<i>&lt;sge_root&gt;/&lt;cell&gt;/spool/&lt;host&gt;</i>
	Default execution host spool directory
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file
<i>&lt;sge_root&gt;/bin/&lt;arch&gt;/qloadsensor</i>
	Default load sensor
<i>&lt;sge_root&gt;/bin/&lt;arch&gt;/qidle</i>
	Idle load sensor per USE_QIDLE in execd_params
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/sgepasswd</i>
	Password information used on Microsoft Windows hosts.  See
<i>sgepasswd</i>(5).</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5), <i><a href="/docs/linux/man/5-load_parameters/">load_parameters</a></i>(5), <i><a href="/docs/linux/man/5-sgepasswd/">sgepasswd</a></i>(5), <i><a href="/docs/linux/man/8-sge_shepherd/">sge_shepherd</a></i>(8), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
