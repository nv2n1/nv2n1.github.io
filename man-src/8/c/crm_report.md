---
title: "crm_report(8)"
name: "crm_report"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_report/"
description: "crm_report – Part of the Pacemaker cluster resource manager"
---

<p>crm_report – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_report [options] [DEST]</code></pre><h2>DESCRIPTION</h2>
<p>crm_report - Create archive of everything needed when reporting cluster problems</p> <h3>Required option:</h3>
<dl> 
<dt><b>-f</b>, <b>--from</b> TIME</dt> 
<dd>time prior to problems beginning (as &quot;YYYY-M-D H:M:S&quot; including the quotes)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>increase verbosity (may be specified multiple times)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this message</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display software version</dd> 
<dt><b>--features</b></dt> 
<dd>display software features</dd> 
<dt><b>-t</b>, <b>--to</b> TIME</dt> 
<dd>time at which all problems were resolved (as &quot;YYYY-M-D H:M:S&quot; including the quotes; default &quot;now&quot;)</dd> 
<dt><b>-T</b>, <b>--cts</b> TEST</dt> 
<dd>CTS test or set of tests to extract</dd> 
<dt><b>--cts-log</b></dt> 
<dd>CTS master logfile</dd> 
<dt><b>-n</b>, <b>--nodes</b> NODES</dt> 
<dd>node names for this cluster (only needed if cluster is not active on this host; accepts <b>-n</b> &quot;a b&quot; or <b>-n</b> a <b>-n</b> b)</dd> 
<dt><b>-M</b></dt> 
<dd>do not search for cluster logs</dd> 
<dt><b>-l</b>, <b>--logfile</b> FILE</dt> 
<dd>log file to collect (in addition to detected logs if <b>-M</b> is not specified; may be specified multiple times)</dd> 
<dt><b>-p</b> PATT</dt> 
<dd>additional regular expression to match variables to be masked in output (default: &quot;passw.*&quot;)</dd> 
<dt><b>-L</b> PATT</dt> 
<dd>additional regular expression to match in log files for analysis (default: CRIT: ERROR:)</dd> 
<dt><b>-S</b>, <b>--single-node</b></dt> 
<dd>don't attempt to collect data from other nodes</dd> 
<dt><b>-c</b>, <b>--cluster</b> TYPE</dt> 
<dd>force the cluster type instead of detecting (currently only corosync is supported)</dd> 
<dt><b>-C</b>, <b>--corosync</b></dt> 
<dd>force the cluster type to be corosync</dd> 
<dt><b>-u</b>, <b>--user</b> USER</dt> 
<dd>username to use when collecting data from other nodes (default root)</dd> 
<dt><b>-D</b>, <b>--max-depth</b></dt> 
<dd>search depth to use when attempting to locate files</dd> 
<dt><b>-e</b>, <b>--rsh</b></dt> 
<dd>command to use to run commands on other nodes (default ssh <b>-T</b>)</dd> 
<dt><b>-d</b>, <b>--as-directory</b></dt> 
<dd>leave result as a directory tree instead of archiving</dd> 
<dt><b>--sos-mode</b></dt> 
<dd>use defaults suitable for being called by sosreport tool (behavior subject to change and not useful to end users)</dd> 
<dt>DEST, <b>--dest</b> DEST</dt> 
<dd>custom destination directory or file name</dd>
</dl>
<p>crm_report works best when run from a cluster node on a running cluster, but can be run from a stopped cluster node or a Pacemaker Remote node.</p>
<p>If neither <b>--nodes</b> nor <b>--single-node</b> is given, crm_report will guess the node list, but may have trouble detecting Pacemaker Remote nodes. Unless <b>--single-node</b> is given, the node names (whether specified by <b>--nodes</b> or detected automatically) must be resolvable and reachable via the command specified by <b>-e</b>/--rsh using the user specified by <b>-u</b>/--user.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd>crm_report -f &quot;2011-12-14 13:05:00&quot; unexplained-apache-failure crm_report -f 2011-12-14 -t 2011-12-15 something-that-took-multiple-days crm_report -f 13:05:00 -t 13:12:00 brief-outage</dd>
</dl>
