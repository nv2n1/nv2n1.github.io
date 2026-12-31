---
title: "dlm_tool(8)"
name: "dlm_tool"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dlm_tool/"
description: "dlm_tool – a utility for the dlm and dlm_controld daemon"
---

<p>dlm_tool – a utility for the dlm and dlm_controld daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>dlm_tool [COMMAND] [OPTIONS] [ name ]</code></pre><h2>COMMANDS</h2>
<p><b>ls</b> <br/> Display dlm_controld internal lockspace state.</p>
<p><b>status</b> <br/> Dump dlm_controld daemon state.</p>
<p><b>dump</b> <br/> Dump dlm_controld debug buffer.</p>
<p><b>dump_config</b> <br/> Dump dlm_controld config settings.</p>
<p><b>reload_config</b> <br/> Reload dlm_controld config settings from dlm.conf.</p>
<p><b>set_config</b><i> setting</i><b>=</b><i>value</i> <br/> Set dlm_controld config settings in the currently running daemon.</p>
<p><b>fence_ack</b><i> nodeid</i> <br/> Cancel a waiting fencing operation and consider it successful.</p>
<p><b>log_plock</b> <br/> Dump dlm_controld plock debug buffer.</p>
<p><b>plocks</b><i> lockspace_name</i> <br/> Dump posix locks from dlm_controld for the lockspace.</p>
<p><b>join</b><i> lockspace_name</i> <br/> Join a lockspace.</p>
<p><b>leave</b><i> lockspace_name</i> <br/> Leave a lockspace.</p>
<p><b>joinleave</b><i> lockspace_name</i> <br/> Join then immediately leave a lockspace (for testing only.)</p>
<p><b>lockdebug</b><i> lockspace_name</i> <br/> Complete display of locks from the lockspace.</p>
<p><b>lockdump</b><i> lockspace_name</i> <br/> Minimal display of locks from the lockspace (deprecated).</p>
<p><b>run</b><i> command</i> <br/> Run command and check for result (for lvmlockd only.)</p>
<p><b>run_start</b><i> command</i> <br/> Run command and don't check for result.</p>
<p><b>run_check</b><i> uuid</i> <br/> Check status of a command that was run.</p>
<p><b>run_cancel</b><i> uuid</i> <br/> Cancel a command that was run and is not yet done.</p>
<p><b>run_list</b> <br/> Dump a list of running commands.</p>

 <h2>OPTIONS</h2>
<p><b>-n</b> Show all node information from dlm_tool ls.</p>
<p><b>-d</b> 0|1 Resource directory off/on in join, default 0</p>
<p><b>-e</b> 0|1 Exclusive create off/on in join, default 0</p>
<p><b>-f</b> 0|1 FS (filesystem) flag off/on in join, default 0</p>
<p><b>-i</b><i> sec</i> Seconds to wait in run_check.</p>
<p><b>-m</b><i> mode</i> Permission mode for lockspace device (octal), default 0600</p>
<p><b>-s</b> Summary following lockdebug output (experiemental)</p>
<p><b>-v</b> Verbose lockdebug or status output</p>
<p><b>-w</b> Wide lockdebug output</p>
<p><b>-M</b> Include MSTCPY locks in lockdump output</p>
<p><b>-h</b> Print help, then exit</p>
<p><b>-V</b> Print program version information, then exit</p>

 <h2>USAGE</h2> <h3>fence_ack</h3>
<p>See dlm_tool status for information about waiting fencing operations for specific nodeid's.</p>
 <h3>set_config</h3>
<p>dlm_tool set_config can change certain config settings in the currently running dlm_controld. Supported options:</p>

<pre>daemon_debug
log_debug
debug_logfile
plock_debug
plock_rate_limit
drop_resources_time
drop_resources_count
drop_resources_age
post_join_delay
enable_quorum_fencing
enable_quorum_lockspace
repeat_failed_fencing</pre>
<p>Special cases to revert a previous set_config and restore the previous value (from default or dlm.conf):</p>
<p><b>dlm_tool set_config</b> <i>setting</i>=<b>restore</b> <br/> restores a single setting.</p>
<p><b>dlm_tool set_config restore_all</b> <br/> restores all settings.</p>
 <h3>dump_config</h3>
<p>A config setting may have been set from: the default, the dlm_controld command line, dlm.conf at startup, dlm.conf from reload_config, dlm_tool set_config. The dump_config output indicates how values were set:</p>

<dl> 
<dt>setting=value</dt> 
<dd>default value.  </dd> 
<dt>setting=value (cli option)</dt> 
<dd>Set from a dlm_controld command line option.  </dd> 
<dt>setting=value (dlm.conf)</dt> 
<dd>Set from dlm.conf (at startup or reload.)  </dd> 
<dt>setting=value (set_config)</dt> 
<dd>Set from dlm_tool set_config.   </dd>
</dl> <h2>EXAMPLES</h2> <h3>dump_config</h3>
<pre>$ dlm_tool dump_config | head -n 5
daemon_debug=1 (set_config)
foreground=0
log_debug=1 (dlm.conf)
protocol=detect</pre>
<p>In this case, daemon_debug is set by set_config, log_debug is set from dlm.conf, foreground and protocol are using default values.</p>
 <h3>set_config</h3>
<pre>$ dlm_tool dump_config | grep log_debug
log_debug=1 (dlm.conf)
$ dlm_tool set_config &quot;log_debug=0&quot;
set_config done
$ dlm_tool dump_config | grep log_debug
log_debug=0 (set_config)
$ dlm_tool set_config &quot;log_debug=restore&quot;
set_config done
$ dlm_tool dump_config | grep log_debug
log_debug=1 (dlm.conf)</pre>
<p>log_debug is set by dlm.conf (value is 1), then run set_config to change to 0, then use restore to restore to dlm.conf setting.</p>

 <h3>set_config</h3>
<pre>$ dlm_tool dump_config | grep _debug
daemon_debug=0
log_debug=1 (dlm.conf)
plock_debug=0
$ dlm_tool set_config &quot;daemon_debug=1 log_debug=1 plock_debug=1&quot;
set_config done
$ dlm_tool dump_config | grep _debug
daemon_debug=1 (set_config)
log_debug=1 (set_config)
plock_debug=1 (set_config)
$ dlm_tool set_config &quot;restore_all&quot;
set_config done
$ dlm_tool dump_config | grep _debug
daemon_debug=0
log_debug=1 (dlm.conf)
plock_debug=0</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dlm_controld/">dlm_controld</a></b>(8), <b><a href="/docs/linux/man/5-dlm-conf/">dlm.conf</a></b>(5)</p>
