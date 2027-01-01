---
title: "crm_attribute(8)"
name: "crm_attribute"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_attribute/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_attribute -n &lt;attribute&gt; &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>crm_attribute - query and update Pacemaker cluster options and node attributes</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-selections</b></dt> 
<dd>Show selecting options</dd> 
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
</dl> <h3>Selecting attributes:</h3>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>With <b>-L</b>/--list-options, include advanced and deprecated options in the output. This is always treated as true when <b>--output-as</b>=<i>xml</i> is specified.</dd> 
<dt><b>-i</b>, <b>--id</b>=<i>XML_ID</i></dt> 
<dd>(Advanced) Operate on instance of specified attribute with this XML ID</dd> 
<dt><b>-n</b>, <b>--name</b>=<i>NAME</i></dt> 
<dd>Operate on attribute or option with this name. For queries, this is optional, in which case all matching attributes will be returned.</dd> 
<dt><b>-P</b>, <b>--pattern</b>=<i>PATTERN</i></dt> 
<dd>Operate on all attributes matching this pattern (with <b>-v</b>, <b>-D</b>, or <b>-G</b>)</dd> 
<dt><b>-p</b>, <b>--promotion</b>=<i>RESOURCE</i></dt> 
<dd>Operate on node attribute used as promotion score for specified resource, or resource given in OCF_RESOURCE_INSTANCE environment variable if none is specified; this also defaults <b>-l</b>/--lifetime to reboot (normally invoked from an OCF resource agent)</dd> 
<dt><b>-s</b>, <b>--set-name</b>=<i>NAME</i></dt> 
<dd>(Advanced) Operate on instance of specified attribute that is within set with this XML ID</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-L</b>, <b>--list-options</b>=<i>TYPE</i></dt> 
<dd>List all available options of the given type. Allowed values: cluster</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Delete the attribute/option (with <b>-n</b> or <b>-P</b>)</dd> 
<dt><b>-G</b>, <b>--query</b></dt> 
<dd>Query the current value of the attribute/option. See also: <b>-n</b>, <b>-P</b></dd> 
<dt><b>-v</b>, <b>--update</b>=<i>VALUE</i></dt> 
<dd>Update the value of the attribute/option (with <b>-n</b> or <b>-P</b>)</dd>
</dl> <h3>Additional options:</h3>
<dl> 
<dt><b>-d</b>, <b>--default</b>=<i>VALUE</i></dt> 
<dd>(Advanced) Default value to display if none is found in configuration</dd> 
<dt><b>-l</b>, <b>--lifetime</b>=<i>LIFETIME</i></dt> 
<dd>Lifetime of the node attribute. Valid values: reboot, forever</dd> 
<dt><b>-N</b>, <b>--node</b>=<i>NODE</i></dt> 
<dd>Set a node attribute for named node (instead of a cluster option). See also: <b>-l</b></dd> 
<dt><b>-t</b>, <b>--type</b>=<i>SECTION</i></dt> 
<dd>Which part of the configuration to update/delete/query the option in. Valid values: crm_config, rsc_defaults, op_defaults, tickets</dd> 
<dt><b>--score</b></dt> 
<dd>Treat new attribute values as atomic score updates where possible (with <b>--update</b>/-v, when running against a CIB file or updating an attribute outside the status section; enabled by default if <b>--promotion</b>/-p is specified)</dd> 
<dt>This currently happens by default and cannot be disabled, but</dt> 
<dd>this default behavior is deprecated and will be removed in a future release (exception: this will remain the default with <b>--promotion</b>/-p). Set this flag if this behavior is desired.</dd> 
<dt>This option takes effect when updating XML attributes. For an</dt> 
<dd>attribute named &quot;name&quot;, if the new value is &quot;name++&quot; or &quot;name+=X&quot; for some score X, the new value is set as follows:</dd> 
<dt>* If attribute &quot;name&quot; is not already set to some value in</dt> 
<dd>the element being updated, the new value is set as a literal string.</dd> 
<dt>* If the new value is &quot;name++&quot;, then the attribute is set to</dt> 
<dd>its existing value (parsed as a score) plus 1.</dd> 
<dt>* If the new value is &quot;name+=X&quot; for some score X, then the</dt> 
<dd>attribute is set to its existing value plus X, where the existing value and X are parsed and added as scores.</dd> 
<dt>Scores are integer values capped at INFINITY and <b>-INFINITY</b>.</dt> 
<dd>Refer to Pacemaker Explained for more details on scores, including how they are parsed and added.</dd> 
<dt><b>-W</b>, <b>--wait</b>=<i>UNTIL</i></dt> 
<dd>Wait for some event to occur before returning. Values are 'no' (wait only for the attribute daemon to acknowledge the request), 'local' (wait until the change has propagated to where a local query will return the request value, or the value set by a later request), or 'cluster' (wait until the change has propagated to where a query anywhere on the cluster will return the requested value, or the value set by a later request). Default is 'no'. (with <b>-N</b>, and one of <b>-D</b> or <b>-u</b>)</dd> 
<dt><b>-z</b>, <b>--utilization</b></dt> 
<dd>Set an utilization attribute for the node.</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only the value on stdout</dd>
</dl> <h2>EXAMPLES</h2>
<p>Add new node attribute called 'location' with the value of 'office' for host 'myhost':</p>
<dl> 
 
<dd>crm_attribute --node myhost --name location --update office</dd>
</dl>
<p>Query the value of the 'location' node attribute for host 'myhost':</p>
<dl> 
 
<dd>crm_attribute --node myhost --name location --query</dd>
</dl>
<p>Change the value of the 'location' node attribute for host 'myhost':</p>
<dl> 
 
<dd>crm_attribute --node myhost --name location --update backoffice</dd>
</dl>
<p>Delete the 'location' node attribute for host 'myhost':</p>
<dl> 
 
<dd>crm_attribute --node myhost --name location --delete</dd>
</dl>
<p>Query the value of the 'cluster-delay' cluster option:</p>
<dl> 
 
<dd>crm_attribute --type crm_config --name cluster-delay --query</dd>
</dl>
<p>Query value of the 'cluster-delay' cluster option and print only the value:</p>
<dl> 
 
<dd>crm_attribute --type crm_config --name cluster-delay --query --quiet</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
