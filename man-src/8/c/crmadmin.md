---
title: "crmadmin(8)"
name: "crmadmin"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crmadmin/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crmadmin [options] [node]</code></pre><h2>DESCRIPTION</h2>
<p>query and manage the Pacemaker controller</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-command</b></dt> 
<dd>Show command options</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-S</b>, <b>--status</b>=<i>NODE</i></dt> 
<dd>Display the status of the specified node. Result is state of node's internal finite state machine, which can be useful for debugging</dd> 
<dt><b>-P</b>, <b>--pacemakerd</b></dt> 
<dd>Display the status of local pacemakerd. Result is the state of the sub-daemons watched by pacemakerd.</dd> 
<dt><b>-D</b>, <b>--dc_lookup</b></dt> 
<dd>Display the uname of the node co-ordinating the cluster. This is an internal detail rarely useful to administrators except when deciding on which node to examine the logs.</dd> 
<dt><b>-N</b>, <b>--nodes</b>=<i>TYPE</i></dt> 
<dd>Display the uname of all member nodes [optionally filtered by type (comma-separated)] Types: all (default), cluster, guest, remote</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-t</b>, <b>--timeout</b>=<i>DURATION</i></dt> 
<dd>Time to wait before declaring the operation failed (default 30s; use 0 to disable timeout)</dd> 
<dt><b>-B</b>, <b>--bash-export</b></dt> 
<dd>Display nodes as shell commands of the form 'export uname=uuid' (valid with <b>-N</b>/--nodes)</dd> 
<dt><b>-i</b>, <b>--ipc-name</b>=<i>NAME</i></dt> 
<dd>Name to use for ipc instead of 'crmadmin' (with <b>-P</b>/--pacemakerd).</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Display only the essential query information</dd>
</dl> <h2>NOTES</h2>
<p>DURATION in any command line option can be specified as an integer number of seconds, an integer plus units (ms, msec, us, usec, s, sec, m, min, h, or hr), or an ISO 8601 period specification.</p> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
