---
title: "crm_simulate(8)"
name: "crm_simulate"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_simulate/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_simulate &lt;data source&gt; &lt;operation&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>crm_simulate - simulate a Pacemaker cluster's response to events</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-operations</b></dt> 
<dd>Show operations options</dd> 
<dt><b>--help-synthetic</b></dt> 
<dd>Show synthetic cluster event options</dd> 
<dt><b>--help-artifact</b></dt> 
<dd>Show artifact options</dd> 
<dt><b>--help-source</b></dt> 
<dd>Show data source options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Operations:</h3>
<dl> 
<dt><b>-R</b>, <b>--run</b></dt> 
<dd>Process the supplied input and show what actions the cluster will take in response</dd> 
<dt><b>-S</b>, <b>--simulate</b></dt> 
<dd>Like <b>--run</b>, but also simulate taking those actions and show the resulting new status</dd> 
<dt><b>-X</b>, <b>--in-place</b></dt> 
<dd>Like <b>--simulate</b>, but also store the results back to the input file</dd> 
<dt><b>-A</b>, <b>--show-attrs</b></dt> 
<dd>Show node attributes</dd> 
<dt><b>-c</b>, <b>--show-failcounts</b></dt> 
<dd>Show resource fail counts</dd> 
<dt><b>-s</b>, <b>--show-scores</b></dt> 
<dd>Show allocation scores</dd> 
<dt><b>-U</b>, <b>--show-utilization</b></dt> 
<dd>Show utilization information</dd> 
<dt><b>-P</b>, <b>--profile</b>=<i>DIR</i></dt> 
<dd>Process all the XML files in the named directory to create profiling data</dd> 
<dt><b>-N</b>, <b>--repeat</b>=<i>N</i></dt> 
<dd>With <b>--profile</b>, repeat each test N times and print timings</dd>
</dl> <h3>Synthetic Cluster Events:</h3>
<dl> 
<dt><b>-u</b>, <b>--node-up</b>=<i>NODE</i></dt> 
<dd>Simulate bringing a node online</dd> 
<dt><b>-d</b>, <b>--node-down</b>=<i>NODE</i></dt> 
<dd>Simulate taking a node offline</dd> 
<dt><b>-f</b>, <b>--node-fail</b>=<i>NODE</i></dt> 
<dd>Simulate a node failing</dd> 
<dt><b>-i</b>, <b>--op-inject</b>=<i>OPSPEC</i></dt> 
<dd>Generate a failure for the cluster to react to in the simulation. See `Operation Specification` help for more information.</dd> 
<dt><b>-F</b>, <b>--op-fail</b>=<i>OPSPEC</i></dt> 
<dd>If the specified task occurs during the simulation, have it fail with return code ${rc}. The transition will normally stop at the failed action. Save the result with <b>--save-output</b> and re-run with <b>--xml-file</b>. See `Operation Specification` help for more information.</dd> 
<dt><b>-t</b>, <b>--set-datetime</b>=<i>DATETIME</i></dt> 
<dd>Set date/time (ISO 8601 format, see https://en.wikipedia.org/wiki/ISO_8601)</dd> 
<dt><b>-q</b>, <b>--quorum</b>=<i>QUORUM</i></dt> 
<dd>Set to '1' (or 'true') to indicate cluster has quorum</dd> 
<dt><b>-w</b>, <b>--watchdog</b>=<i>DEVICE</i></dt> 
<dd>Set to '1' (or 'true') to indicate cluster has an active watchdog device</dd> 
<dt><b>-g</b>, <b>--ticket-grant</b>=<i>TICKET</i></dt> 
<dd>Simulate granting a ticket</dd> 
<dt><b>-r</b>, <b>--ticket-revoke</b>=<i>TICKET</i></dt> 
<dd>Simulate revoking a ticket</dd> 
<dt><b>-b</b>, <b>--ticket-standby</b>=<i>TICKET</i></dt> 
<dd>Simulate making a ticket standby</dd> 
<dt><b>-e</b>, <b>--ticket-activate</b>=<i>TICKET</i></dt> 
<dd>Simulate activating a ticket</dd>
</dl> <h3>Artifact Options:</h3>
<dl> 
<dt><b>-I</b>, <b>--save-input</b>=<i>FILE</i></dt> 
<dd>Save the input configuration to the named file</dd> 
<dt><b>-O</b>, <b>--save-output</b>=<i>FILE</i></dt> 
<dd>Save the output configuration to the named file</dd> 
<dt><b>-G</b>, <b>--save-graph</b>=<i>FILE</i></dt> 
<dd>Save the transition graph (XML format) to the named file</dd> 
<dt><b>-D</b>, <b>--save-dotfile</b>=<i>FILE</i></dt> 
<dd>Save the transition graph (DOT format) to the named file</dd> 
<dt><b>-a</b>, <b>--all-actions</b></dt> 
<dd>Display all possible actions in DOT graph (even if not part of transition)</dd>
</dl> <h3>Data Source:</h3>
<dl> 
<dt><b>-L</b>, <b>--live-check</b></dt> 
<dd>Connect to CIB manager and use the current CIB contents as input</dd> 
<dt><b>-x</b>, <b>--xml-file</b>=<i>FILE</i></dt> 
<dd>Retrieve XML from the named file</dd> 
<dt><b>-p</b>, <b>--xml-pipe</b></dt> 
<dd>Retrieve XML from stdin</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Display only essential output</dd>
</dl> <h2>OPERATION SPECIFICATION</h2>
<p>The OPSPEC in any command line option is of the form ${resource}_${task}_${interval_in_ms}@${node}=${rc} (memcached_monitor_20000@bart.example.com=7, for example). ${rc} is an OCF return code. For more information on these return codes, refer to https://clusterlabs.org/pacemaker/doc/2.1/Pacemaker_Administration/html/agents.html#ocf-return-codes</p> <h2>EXAMPLES</h2>
<p>Pretend a recurring monitor action found memcached stopped on node fred.example.com and, during recovery, that the memcached stop action failed:</p>
<dl> 
 
<dd>crm_simulate -LS --op-inject memcached:0_monitor_20000@bart.example.com=7 --op-fail memcached:0_stop_0@fred.example.com=1 --save-output /tmp/memcached-test.xml</dd>
</dl>
<p>Now see what the reaction to the stop failed would be:</p>
<dl> 
 
<dd>crm_simulate -S --xml-file /tmp/memcached-test.xml</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
