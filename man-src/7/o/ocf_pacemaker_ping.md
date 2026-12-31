---
title: "ocf_pacemaker_ping(7)"
name: "ocf_pacemaker_ping"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_pacemaker_ping/"
description: "ocf_pacemaker_ping – node connectivity"
---

<p>ocf_pacemaker_ping – node connectivity</p> <h2>SYNOPSIS</h2>
<p>[OCF_RESKEY_pidfile=string] [OCF_RESKEY_dampen=integer] [OCF_RESKEY_name=string] [OCF_RESKEY_multiplier=integer] [OCF_RESKEY_host_list=string] [OCF_RESKEY_attempts=integer] [OCF_RESKEY_timeout=integer] [OCF_RESKEY_options=string] [OCF_RESKEY_failure_score=integer] [OCF_RESKEY_use_fping=boolean] [OCF_RESKEY_debug=string]</p><p>ping [start | stop | monitor | meta-data | validate-all | reload-agent]</p><h2>DESCRIPTION</h2>
<p>Every time the monitor action is run, this resource agent records (in the CIB) the current number of nodes the host can connect to using the system fping (preferred) or ping tool.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>OCF_RESKEY_pidfile</b> = string [/ping-]</p>
<p>PID file</p>
<p><b>OCF_RESKEY_dampen</b> = integer [5s]</p>
<p>Dampening interval</p><p>The time to wait (dampening) further changes occur</p> <p><b>OCF_RESKEY_name</b> = string [pingd]</p>
<p>Attribute name</p><p>The name of the attributes to set. This is the name to be used in the constraints.</p> <p><b>OCF_RESKEY_multiplier</b> = integer [1]</p>
<p>Value multiplier</p><p>The number by which to multiply the number of connected ping nodes by</p> <p><b>OCF_RESKEY_host_list</b> = string []</p>
<p>Host list</p><p>A space separated list of ping nodes to count.</p> <p><b>OCF_RESKEY_attempts</b> = integer [3]</p>
<p>no. of ping attempts</p><p>Number of ping attempts, per host, before declaring it dead</p> <p><b>OCF_RESKEY_timeout</b> = integer [2]</p>
<p>ping timeout in seconds</p><p>How long, in seconds, to wait before declaring a ping lost</p> <p><b>OCF_RESKEY_options</b> = string []</p>
<p>Extra Options</p><p>A catch all for any other options that need to be passed to ping.</p> <p><b>OCF_RESKEY_failure_score</b> = integer []</p>
<p>failure_score</p><p>Resource is failed if the score is less than failure_score. Default never fails.</p> <p><b>OCF_RESKEY_use_fping</b> = boolean [1]</p>
<p>Use fping if available</p><p>Use fping rather than ping, if found. If set to 0, fping will not be used even if present.</p> <p><b>OCF_RESKEY_debug</b> = string [false]</p>
<p>Verbose logging</p><p>Enables to use default attrd_updater verbose logging on every call.</p> <h2>AUTHOR</h2>
<p><b>Andrew Beekhof</b> &lt;andrew@beekhof.net&gt;</p>
<p>Author.</p>
