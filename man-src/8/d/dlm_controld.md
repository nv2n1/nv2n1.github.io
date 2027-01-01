---
title: "dlm_controld(8)"
name: "dlm_controld"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dlm_controld/"
description: "dlm_controld – dlm cluster control daemon"
---

<p>dlm_controld – dlm cluster control daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>dlm_controld [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The kernel dlm requires a user daemon to manage lockspace membership. dlm_controld manages lockspace membership using corosync cpg groups, and translates membership changes into dlm kernel recovery events. dlm_controld also manages posix locks for cluster file systems using the dlm.</p>
 <h2>OPTIONS</h2>
<p>Command line options override a corresponding setting in <b><a href="/docs/linux/man/5-dlm-conf/">dlm.conf</a></b>(5). <br/> For default settings, see dlm_controld -h.</p>
<p><b>--daemon_debug | -D</b> <br/> enable debugging to stderr and don't fork</p>
<p><b>--foreground</b> <br/> don't fork</p>
<p><b>--log_debug | -K</b> <br/> enable kernel dlm debugging messages</p>
<p><b>--protocol | -r</b> <i>str</i> <br/> dlm kernel lowcomms protocol: tcp, sctp, detect</p>
<p><b>--debug_logfile | -L</b> <br/> write debugging to log file</p>
<p><b>--enable_plock | -p</b> 0|1 <br/> enable/disable posix lock support for cluster fs</p>
<p><b>--plock_debug | -P</b> <br/> enable plock debugging</p>
<p><b>--plock_rate_limit | -l</b> <i>int</i> <br/> limit rate of plock operations (0 for none)</p>
<p><b>--plock_ownership | -o</b> 0|1 <br/> enable/disable plock ownership</p>
<p><b>--drop_resources_time | -t</b> <i>int</i> <br/> plock ownership drop resources time (milliseconds)</p>
<p><b>--drop_resources_count | -c</b> <i>int</i> <br/> plock ownership drop resources count</p>
<p><b>--drop_resources_age | -a</b> <i>int</i> <br/> plock ownership drop resources age (milliseconds)</p>
<p><b>--post_join_delay | -j</b> <i>int</i> <br/> seconds to delay fencing after cluster join</p>
<p><b>--enable_fencing | -f</b> 0|1 <br/> enable/disable fencing</p>
<p><b>--enable_concurrent_fencing</b> 0|1 <br/> enable/disable concurrent fencing</p>
<p><b>--enable_startup_fencing | -s</b> 0|1 <br/> enable/disable startup fencing</p>
<p><b>--enable_quorum_fencing | -q</b> 0|1 <br/> enable/disable quorum requirement for fencing</p>
<p><b>--enable_quorum_lockspace</b> 0|1 <br/> enable/disable quorum requirement for lockspace operations</p>
<p><b>--enable_helper</b> 0|1 <br/> enable/disable helper process for running commands</p>
<p><b>--repeat_failed_fencing</b> 0|1 <br/> enable/disable retrying after fencing fails</p>
<p><b>--fence_all</b> <i>str</i> <br/> fence all nodes with this agent</p>
<p><b>--unfence_all</b> <br/> enable unfencing self with fence_all agent</p>
<p><b>--help | -h</b> <br/> print this help, then exit</p>
<p><b>--version | -V</b> <br/> Print program version information, then exit</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dlm_tool/">dlm_tool</a></b>(8), <b><a href="/docs/linux/man/5-dlm-conf/">dlm.conf</a></b>(5)</p>
