---
title: "attrd_updater(8)"
name: "attrd_updater"
section: "8"
letter: "a"
url: "/docs/linux/man/8-attrd_updater/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>attrd_updater {-n &lt;attribute&gt; | -P &lt;pattern&gt;} &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>query and update Pacemaker node attributes</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-required</b></dt> 
<dd>Show required arguments</dd> 
<dt><b>--help-command</b></dt> 
<dd>Show command options (mutually exclusive)</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Required Arguments:</h3>
<dl> 
<dt><b>-n</b>, <b>--name</b>=<i>NAME</i></dt> 
<dd>The attribute's name</dd> 
<dt><b>-P</b>, <b>--pattern</b>=<i>PATTERN</i></dt> 
<dd>Operate on all attributes matching this pattern (with <b>-B</b>, <b>-D</b>, <b>-U</b>, or <b>-Y</b>)</dd>
</dl> <h3>Command:</h3>
<dl> 
<dt><b>-U</b>, <b>--update</b>=<i>VALUE</i></dt> 
<dd>Update attribute's value. Required: <b>-n</b>/--name or <b>-P</b>/--pattern. Optional: <b>-d</b>/--delay (if specified, the delay will be used if the attribute needs to be created, but ignored if the attribute already exists), <b>-s</b>/--set, <b>-p</b>/--private, <b>-W</b>/--wait, <b>-z</b>/--utilization.</dd> 
<dt><b>-B</b>, <b>--update-both</b>=<i>VALUE</i></dt> 
<dd>Update attribute's value and time to wait (dampening) in the attribute manager. If this changes the value or dampening, the attribute will also be written to the cluster configuration, so be aware that repeatedly changing the dampening reduces its effectiveness. Requires <b>-d</b>/--delay</dd> 
<dt><b>-Y</b>, <b>--update-delay</b></dt> 
<dd>Update attribute's dampening in the attribute manager. If this changes the dampening, the attribute will also be written to the cluster configuration, so be aware that repeatedly changing the dampening reduces its effectiveness. Requires <b>-d</b>/--delay</dd> 
<dt><b>-Q</b>, <b>--query</b></dt> 
<dd>Query the attribute's value from the attribute manager. By default this will query the value of the attribute on the local node. Use <b>-N</b>/--node for the value on a given node, or <b>-A</b>/--all for the value on all nodes.</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Unset attribute from the attribute manager. At the moment, there is no way to remove an attribute. This option will instead set its value to the empty string.</dd> 
<dt><b>-R</b>, <b>--refresh</b></dt> 
<dd>(Advanced) Force the attribute manager to resend all current values to the CIB</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-d</b>, <b>--delay</b>=<i>SECONDS</i></dt> 
<dd>The time to wait (dampening) in seconds for further changes before sending to the CIB</dd> 
<dt><b>-s</b>, <b>--set</b>=<i>SET</i></dt> 
<dd>(Advanced) The attribute set in which to place the value</dd> 
<dt><b>-N</b>, <b>--node</b>=<i>NODE</i></dt> 
<dd>Use the named node for setting and querying the attribute (instead of the local one)</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Show values of the attribute for all nodes (query only)</dd> 
<dt><b>-l</b>, <b>--lifetime</b>=<i>SECTION</i></dt> 
<dd>(Not yet implemented) Lifetime of the node attribute (silently ignored by cluster)</dd> 
<dt><b>-p</b>, <b>--private</b></dt> 
<dd>If this creates a new attribute, never write the attribute to CIB</dd> 
<dt><b>-W</b>, <b>--wait</b>=<i>UNTIL</i></dt> 
<dd>Wait for some event to occur before returning. Values are 'no' (wait only for the attribute daemon to acknowledge the request), 'local' (wait until the change has propagated to where a local query will return the request value, or the value set by a later request), or 'cluster' (wait until the change has propagated to where a query anywhere on the cluster will return the requested value, or the value set by a later request). Default is 'no'.</dd> 
<dt><b>-z</b>, <b>--utilization</b></dt> 
<dd>When creating a new attribute, create it as a node utilization attribute instead of an instance attribute. If the attribute already exists, its existing type (utilization vs. instance) will be used regardless. (with <b>-B</b>, <b>-U</b>, <b>-Y</b>)</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://bugs.clusterlabs.org/enter_bug.cgi?product=Pacemaker</p>
