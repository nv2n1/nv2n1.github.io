---
title: "sge_shadowd(8)"
name: "sge_shadowd"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sge_shadowd/"
description: "sge_shadowd – Grid Engine shadow master daemon"
---

<p>sge_shadowd – Grid Engine shadow master daemon</p> <h2>SYNOPSIS</h2>
<pre><code>sge_shadowd</code></pre><h2>DESCRIPTION</h2>
<p><i>sge_shadowd</i> is a &quot;light weight&quot; process which can be run on so-called shadow master hosts in a Grid Engine cluster to detect failure of the current Grid Engine master daemon, <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), and to start-up a new <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) on the host on which the <i>sge_shadowd</i> runs. If multiple shadow daemons are active in a cluster, they run a protocol which ensures that only one of them will start-up a new master daemon.</p>
<p>The hosts suitable as shadow master hosts must have shared root read/write access to the directory <i>$SGE_ROOT/$SGE_CELL/common</i>, as well as to the master daemon spool directory (by default <i>$SGE_ROOT/$SGE_CELL/spool/qmaster</i>). The names of the shadow master hosts need to be contained in the file <i>$SGE_ROOT/$xQS_NAME_Sxx_CELL/common/shadow_masters</i>.</p> <h2>RESTRICTIONS</h2>
<p><i>sge_shadowd</i> may only be started by root.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>sge_shadowd</i> uses (in order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the TCP port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd> 
<dt><b>SGE_DELAY_TIME</b></dt> 
<dd>This variable controls the time for which <i>sge_shadowd</i> pauses if a takeover bid fails. This value is used only when there are multiple <i>sge_shadowd</i> instances and they are contending to be the master. The default is 600 seconds.</dd> 
<dt><b>SGE_CHECK_INTERVAL</b></dt> 
<dd>This variable controls the interval between <i>sge_shadowd</i> checks of the heartbeat file (60 seconds by default).</dd> 
<dt><b>SGE_GET_ACTIVE_INTERVAL</b></dt> 
<dd>This variable controls the interval between attempts by a <i>sge_shadowd</i> instance to take over when the heartbeat file has not changed. The default is 240 seconds.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common</i>
	Default configuration directory
<i>&lt;sge_root&gt;/&lt;cell&gt;/common/shadow_masters</i>
	Shadow master hostname file.
<i>&lt;sge_root&gt;/&lt;cell&gt;/spool/qmaster</i>
	Default master daemon spool directory
<i>&lt;sge_root&gt;/&lt;cell&gt;/spool/qmaster/heartbeat</i>
	The heartbeat file.</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8)</p>

 <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
