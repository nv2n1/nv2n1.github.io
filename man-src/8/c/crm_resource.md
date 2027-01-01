---
title: "crm_resource(8)"
name: "crm_resource"
section: "8"
letter: "c"
url: "/docs/linux/man/8-crm_resource/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>crm_resource &lt;query&gt;|&lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>crm_resource - perform tasks related to Pacemaker cluster resources</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-output</b></dt> 
<dd>Show output help</dd> 
<dt><b>--help-queries</b></dt> 
<dd>Show query help</dd> 
<dt><b>--help-commands</b></dt> 
<dd>Show command help</dd> 
<dt><b>--help-locations</b></dt> 
<dd>Show location help</dd> 
<dt><b>--help-advanced</b></dt> 
<dd>Show advanced option help</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>--output-as</b>=<i>FORMAT</i></dt> 
<dd>Specify output format as one of: text (default), xml</dd> 
<dt><b>--output-to</b>=<i>DEST</i></dt> 
<dd>Specify file name for output (or &quot;-&quot; for stdout)</dd>
</dl> <h3>Queries:</h3>
<dl> 
<dt><b>-L</b>, <b>--list</b></dt> 
<dd>List all cluster resources with status</dd> 
<dt><b>-l</b>, <b>--list-raw</b></dt> 
<dd>List IDs of all instantiated resources (individual members rather than groups etc.)</dd> 
<dt><b>-O</b>, <b>--list-operations</b></dt> 
<dd>List active resource operations, optionally filtered by <b>--resource</b> and/or <b>--node</b></dd> 
<dt><b>-o</b>, <b>--list-all-operations</b></dt> 
<dd>List all resource operations, optionally filtered by <b>--resource</b> and/or <b>--node</b></dd> 
<dt><b>--list-options</b>=<i>TYPE</i></dt> 
<dd>List all available options of the given type. Allowed values: primitive (primitive resource meta-attributes), fencing (parameters common to all fencing resources)</dd> 
<dt><b>--list-standards</b></dt> 
<dd>List supported standards</dd> 
<dt><b>--list-ocf-providers</b></dt> 
<dd>List all available OCF providers</dd> 
<dt><b>--list-agents</b>=<i>STD</i>:PROV</dt> 
<dd>List all agents available for the named standard and/or provider</dd> 
<dt><b>--list-ocf-alternatives</b>=<i>AGENT</i></dt> 
<dd>List all available providers for the named OCF agent</dd> 
<dt><b>--show-metadata</b>=<i>SPEC</i></dt> 
<dd>Show the metadata for the named class:provider:agent</dd> 
<dt><b>-q</b>, <b>--query-xml</b></dt> 
<dd>Show XML configuration of resource (after any template expansion)</dd> 
<dt><b>-w</b>, <b>--query-xml-raw</b></dt> 
<dd>Show XML configuration of resource (before any template expansion)</dd> 
<dt><b>-g</b>, <b>--get-parameter</b>=<i>PARAM</i></dt> 
<dd>Display named parameter for resource (use instance attribute unless <b>--element</b>, <b>--meta</b>, or <b>--utilization</b> is specified)</dd> 
<dt><b>-W</b>, <b>--locate</b></dt> 
<dd>Show node(s) currently running resource</dd> 
<dt><b>-a</b>, <b>--constraints</b></dt> 
<dd>Display the location and colocation constraints that apply to a resource, and if <b>--recursive</b> is specified, to the resources directly or indirectly involved in those colocations. If the named resource is part of a group, or a clone or bundle instance, constraints for the collective resource will be shown unless <b>--force</b> is given.</dd> 
<dt><b>-A</b>, <b>--stack</b></dt> 
<dd>Equivalent to <b>--constraints</b> <b>--recursive</b></dd> 
<dt><b>-Y</b>, <b>--why</b></dt> 
<dd>Show why resources are not running, optionally filtered by <b>--resource</b> and/or <b>--node</b></dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>--validate</b>=<i>LEVEL</i></dt> 
<dd>Validate resource configuration by calling agent's validate-all action. The configuration may be specified either by giving an existing resource name with <b>-r</b>, or by specifying <b>--class</b>, <b>--agent</b>, and <b>--provider</b> arguments, along with any number of <b>--option</b> arguments. An optional LEVEL argument can be given to control the level of checking performed.</dd> 
<dt><b>-C</b>, <b>--cleanup</b></dt> 
<dd>If resource has any past failures, clear its history and fail count. Optionally filtered by <b>--resource</b>, <b>--node</b>, <b>--operation</b> and <b>--interval</b> (otherwise all). <b>--operation</b> and <b>--interval</b> apply to fail counts, but entire history is always clear, to allow current state to be rechecked. If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the clean-up applies to the whole collective resource unless <b>--force</b> is given.</dd> 
<dt><b>-R</b>, <b>--refresh</b></dt> 
<dd>Delete resource's history (including failures) so its current state is rechecked. Optionally filtered by <b>--resource</b> and <b>--node</b> (otherwise all). If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the refresh applies to the whole collective resource unless <b>--force</b> is given.</dd> 
<dt><b>-p</b>, <b>--set-parameter</b>=<i>PARAM</i></dt> 
<dd>Set named parameter for resource (requires <b>-v</b>). Use instance attribute unless <b>--element</b>, <b>--meta</b>, or <b>--utilization</b> is specified.</dd> 
<dt><b>-d</b>, <b>--delete-parameter</b>=<i>PARAM</i></dt> 
<dd>Delete named parameter for resource. Use instance attribute unless <b>--element</b>, <b>--meta</b> or, <b>--utilization</b> is specified.</dd>
</dl> <h3>Locations:</h3>
<dl> 
<dt><b>-M</b>, <b>--move</b></dt> 
<dd>Create a constraint to move resource. If <b>--node</b> is specified, the constraint will be to move to that node, otherwise it will be to ban the current node. Unless <b>--force</b> is specified this will return an error if the resource is already running on the specified node. If <b>--force</b> is specified, this will always ban the current node. Optional: <b>--lifetime</b>, <b>--promoted</b>. NOTE: This may prevent the resource from running on its previous location until the implicit constraint expires or is removed with <b>--clear</b>.</dd> 
<dt><b>-B</b>, <b>--ban</b></dt> 
<dd>Create a constraint to keep resource off a node. Optional: <b>--node</b>, <b>--lifetime</b>, <b>--promoted</b>. NOTE: This will prevent the resource from running on the affected node until the implicit constraint expires or is removed with <b>--clear</b>. If <b>--node</b> is not specified, it defaults to the node currently running the resource for primitives and groups, or the promoted instance of promotable clones with promoted-max=1 (all other situations result in an error as there is no sane default).</dd> 
<dt><b>-U</b>, <b>--clear</b></dt> 
<dd>Remove all constraints created by the <b>--ban</b> and/or <b>--move</b> commands. Requires: <b>--resource</b>. Optional: <b>--node</b>, <b>--promoted</b>, <b>--expired</b>. If <b>--node</b> is not specified, all constraints created by <b>--ban</b> and <b>--move</b> will be removed for the named resource. If <b>--node</b> and <b>--force</b> are specified, any constraint created by <b>--move</b> will be cleared, even if it is not for the specified node. If <b>--expired</b> is specified, only those constraints whose lifetimes have expired will be removed.</dd> 
<dt><b>-e</b>, <b>--expired</b></dt> 
<dd>Modifies the <b>--clear</b> argument to remove constraints with expired lifetimes.</dd> 
<dt><b>-u</b>, <b>--lifetime</b>=<i>TIMESPEC</i></dt> 
<dd>Lifespan (as ISO 8601 duration) of created constraints (with <b>-B</b>, <b>-M</b>) see https://en.wikipedia.org/wiki/ISO_8601#Durations)</dd> 
<dt><b>--promoted</b></dt> 
<dd>Limit scope of command to promoted role (with <b>-B</b>, <b>-M</b>, <b>-U</b>). For <b>-B</b> and <b>-M</b>, previously promoted instances may remain active in the unpromoted role.</dd> 
<dt><b>--master</b></dt> 
<dd>Deprecated: Use <b>--promoted</b> instead</dd>
</dl> <h3>Advanced:</h3>
<dl> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>(Advanced) Delete a resource from the CIB. Required: <b>-t</b></dd> 
<dt><b>-F</b>, <b>--fail</b></dt> 
<dd>(Advanced) Tell the cluster this resource has failed</dd> 
<dt><b>--restart</b></dt> 
<dd>(Advanced) Tell the cluster to restart this resource and anything that depends on it. This temporarily modifies the CIB, and other CIB modifications should be avoided while this is in progress. If a node is fenced because the stop portion of the restart fails, CIB modifications such as target-role may remain.</dd> 
<dt><b>--wait</b></dt> 
<dd>(Advanced) Wait until the cluster settles into a stable state</dd> 
<dt><b>--digests</b></dt> 
<dd>(Advanced) Show parameter hashes that Pacemaker uses to detect configuration changes (only accurate if there is resource history on the specified node). Required: <b>--resource</b>, <b>--node</b>. Optional: any NAME=VALUE parameters will be used to override the configuration (to see what the hash would be with those changes).</dd> 
<dt><b>--force-demote</b></dt> 
<dd>(Advanced) Bypass the cluster and demote a resource on the local node. Unless <b>--force</b> is specified, this will refuse to do so if the cluster believes the resource is a clone instance already running on the local node.</dd> 
<dt><b>--force-stop</b></dt> 
<dd>(Advanced) Bypass the cluster and stop a resource on the local node</dd> 
<dt><b>--force-start</b></dt> 
<dd>(Advanced) Bypass the cluster and start a resource on the local node. Unless <b>--force</b> is specified, this will refuse to do so if the cluster believes the resource is a clone instance already running on the local node.</dd> 
<dt><b>--force-promote</b></dt> 
<dd>(Advanced) Bypass the cluster and promote a resource on the local node. Unless <b>--force</b> is specified, this will refuse to do so if the cluster believes the resource is a clone instance already running on the local node.</dd> 
<dt><b>--force-check</b>=<i>LEVEL</i></dt> 
<dd>(Advanced) Bypass the cluster and check the state of a resource on the local node. An optional LEVEL argument can be given to control the level of checking performed.</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-N</b>, <b>--node</b>=<i>NAME</i></dt> 
<dd>Node name</dd> 
<dt><b>--recursive</b></dt> 
<dd>Follow colocation chains when using <b>--set-parameter</b> or <b>--constraints</b></dd> 
<dt><b>-t</b>, <b>--resource-type</b>=<i>ELEMENT</i></dt> 
<dd>Resource XML element (primitive, group, etc.) (with <b>-D</b>)</dd> 
<dt><b>-v</b>, <b>--parameter-value</b>=<i>PARAM</i></dt> 
<dd>Value to use with <b>-p</b></dd> 
<dt><b>-m</b>, <b>--meta</b></dt> 
<dd>Use resource meta-attribute instead of instance attribute (with <b>-p</b>, <b>-g</b>, <b>-d</b>)</dd> 
<dt><b>-z</b>, <b>--utilization</b></dt> 
<dd>Use resource utilization attribute instead of instance attribute (with <b>-p</b>, <b>-g</b>, <b>-d</b>)</dd> 
<dt><b>--element</b></dt> 
<dd>Use resource element attribute instead of instance attribute (with <b>-p</b>, <b>-g</b>, <b>-d</b>)</dd> 
<dt><b>-n</b>, <b>--operation</b>=<i>OPERATION</i></dt> 
<dd>Operation to clear instead of all (with <b>-C</b> <b>-r</b>)</dd> 
<dt><b>-I</b>, <b>--interval</b>=<i>N</i></dt> 
<dd>Interval of operation to clear (default 0s) (with <b>-C</b> <b>-r</b> <b>-n</b>)</dd> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>The standard the resource agent conforms to (for example, ocf). Use with <b>--agent</b>, <b>--provider</b>, <b>--option</b>, and <b>--validate</b>.</dd> 
<dt><b>--agent</b>=<i>AGENT</i></dt> 
<dd>The agent to use (for example, IPaddr). Use with <b>--class</b>, <b>--provider</b>, <b>--option</b>, and <b>--validate</b>.</dd> 
<dt><b>--provider</b>=<i>PROVIDER</i></dt> 
<dd>The vendor that supplies the resource agent (for example, heartbeat). Use with <b>--class</b>, <b>--agent</b>, <b>--option</b>, and <b>--validate</b>.</dd> 
<dt><b>--option</b>=<i>PARAM</i></dt> 
<dd>Specify a device configuration parameter as NAME=VALUE (may be specified multiple times). Use with <b>--validate</b> and without the <b>-r</b> option.</dd> 
<dt><b>-s</b>, <b>--set-name</b>=<i>ID</i></dt> 
<dd>(Advanced) XML ID of attributes element to use (with <b>-p</b>, <b>-d</b>)</dd> 
<dt><b>-i</b>, <b>--nvpair</b>=<i>ID</i></dt> 
<dd>(Advanced) XML ID of nvpair element to use (with <b>-p</b>, <b>-d</b>)</dd> 
<dt><b>-T</b>, <b>--timeout</b>=<i>N</i></dt> 
<dd>(Advanced) Abort if command does not finish in this time (with <b>--restart</b>, <b>--wait</b>, <b>--force-</b>*)</dd> 
<dt><b>--all</b></dt> 
<dd>List all options, including advanced and deprecated (with <b>--list-options</b>)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force the action to be performed. See help for individual commands for additional behavior.</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd> 
<dt><b>-Q</b>, <b>--quiet</b></dt> 
<dd>Be less descriptive in output.</dd> 
<dt><b>-r</b>, <b>--resource</b>=<i>ID</i></dt> 
<dd>Resource ID</dd>
</dl> <h2>EXAMPLES</h2>
<p>List the available OCF agents:</p>
<dl> 
 
<dd># crm_resource --list-agents ocf</dd>
</dl>
<p>List the available OCF agents from the linux-ha project:</p>
<dl> 
 
<dd># crm_resource --list-agents ocf:heartbeat</dd>
</dl>
<p>Move 'myResource' to a specific node:</p>
<dl> 
 
<dd># crm_resource --resource myResource --move --node altNode</dd>
</dl>
<p>Allow (but not force) 'myResource' to move back to its original location:</p>
<dl> 
 
<dd># crm_resource --resource myResource --clear</dd>
</dl>
<p>Stop 'myResource' (and anything that depends on it):</p>
<dl> 
 
<dd># crm_resource --resource myResource --set-parameter target-role--meta --parameter-value Stopped</dd>
</dl>
<p>Tell the cluster not to manage 'myResource' (the cluster will not attempt to start or stop the resource under any circumstances; useful when performing maintenance tasks on a resource):</p>
<dl> 
 
<dd># crm_resource --resource myResource --set-parameter is-managed--meta --parameter-value false</dd>
</dl>
<p>Erase the operation history of 'myResource' on 'aNode' (the cluster will 'forget' the existing resource state, including any errors, and attempt to recover theresource; useful when a resource had failed permanently and has been repaired by an administrator):</p>
<dl> 
 
<dd># crm_resource --resource myResource --cleanup --node aNode</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
