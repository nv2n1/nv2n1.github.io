---
title: "pcs(8)"
name: "pcs"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pcs/"
description: "pcs – pacemaker/corosync configuration system"
---

<p>pcs – pacemaker/corosync configuration system</p> <h2>SYNOPSIS</h2>
<pre><code>pcs [-f file] [-h] [commands]...</code></pre><h2>DESCRIPTION</h2>
<p>Control and configure pacemaker and corosync.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage and exit.</dd> 
<dt><b>-f</b> file</dt> 
<dd>Perform actions on file instead of active CIB. <br/> Commands supporting the option use the initial state of the specified file as their input and then overwrite the file with the state reflecting the requested operation(s). <br/> A few commands only use the specified file in read-only mode since their effect is not a CIB modification.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print all network traffic and external commands run.</dd> 
<dt><b>--version</b></dt> 
<dd>Print pcs version information. List pcs capabilities if <b>--full</b> is specified.</dd> 
<dt><b>--request-timeout</b>=&lt;timeout&gt;</dt> 
<dd>Timeout for each outgoing request to another node in seconds. Default is 60s.</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt>cluster</dt> 
<dd>Configure cluster options and nodes.</dd> 
<dt>resource</dt> 
<dd>Manage cluster resources.</dd> 
<dt>stonith</dt> 
<dd>Manage fence devices.</dd> 
<dt>constraint</dt> 
<dd>Manage resource constraints.</dd> 
<dt>property</dt> 
<dd>Manage pacemaker properties.</dd> 
<dt>acl</dt> 
<dd>Manage pacemaker access control lists.</dd> 
<dt>qdevice</dt> 
<dd>Manage quorum device provider on the local host.</dd> 
<dt>quorum</dt> 
<dd>Manage cluster quorum settings.</dd> 
<dt>booth</dt> 
<dd>Manage booth (cluster ticket manager).</dd> 
<dt>status</dt> 
<dd>View cluster status.</dd> 
<dt>config</dt> 
<dd>View and manage cluster configuration.</dd> 
<dt>pcsd</dt> 
<dd>Manage pcs daemon.</dd> 
<dt>host</dt> 
<dd>Manage hosts known to pcs/pcsd.</dd> 
<dt>node</dt> 
<dd>Manage cluster nodes.</dd> 
<dt>alert</dt> 
<dd>Manage pacemaker alerts.</dd> 
<dt>client</dt> 
<dd>Manage pcsd client configuration.</dd> 
<dt>dr</dt> 
<dd>Manage disaster recovery configuration.</dd> 
<dt>tag</dt> 
<dd>Manage pacemaker tags.</dd> 
<dt>cib</dt> 
<dd>Manage CIB (Cluster Information Base).</dd>
</dl> <h3>resource</h3>
<dl> 
<dt>[status [&lt;resource id | tag id&gt;] [node=&lt;node&gt;] [<b>--hide-inactive</b>]]</dt> 
<dd>Show status of all currently configured resources. If <b>--hide-inactive</b> is specified, only show active resources. If a resource or tag id is specified, only show status of the specified resource or resources in the specified tag. If node is specified, only show status of resources configured for the specified node.</dd> 
<dt>config [<b>--output-format</b> text|cmd|json] [&lt;resource id&gt;]...</dt> 
<dd>Show options of all currently configured resources or if resource ids are specified show the options for the specified resource ids. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>list [filter] [<b>--nodesc</b>]</dt> 
<dd>Show list of all available resource agents (if filter is provided then only resource agents matching the filter will be shown). If <b>--nodesc</b> is used then descriptions of resource agents are not printed.</dd> 
<dt>describe [&lt;standard&gt;:[&lt;provider&gt;:]]&lt;type&gt; [<b>--full</b>]</dt> 
<dd>Show options for the specified resource. If <b>--full</b> is specified, all options including advanced and deprecated ones are shown.</dd> 
<dt>create &lt;resource id&gt; [&lt;standard&gt;:[&lt;provider&gt;:]]&lt;type&gt; [&lt;resource options&gt;] [<b>op</b> &lt;operation action&gt; &lt;operation options&gt; [&lt;operation action&gt; &lt;operation options&gt;]...] [<b>meta</b> &lt;meta options&gt;] [<b>clone</b> [&lt;clone id&gt;] [&lt;clone meta options&gt;] | <b>promotable</b> [&lt;clone id&gt;] [&lt;promotable meta options&gt;] | <b>--group</b> &lt;group id&gt; [<b>--before</b> &lt;resource id&gt; | <b>--after</b> &lt;resource id&gt;] | <b>bundle</b> &lt;bundle id&gt;] [<b>--disabled</b>] [<b>--agent-validation</b>] [<b>--no-default-ops</b>] [<b>--wait</b>[=n]]</dt> 
 
<dt>create <b>--future</b> &lt;resource id&gt; [&lt;standard&gt;:[&lt;provider&gt;:]]&lt;type&gt; [&lt;resource options&gt;] [<b>op</b> &lt;operation action&gt; &lt;operation options&gt; [&lt;operation action&gt; &lt;operation options&gt;]...] [<b>meta</b> &lt;meta options&gt;] [<b>clone</b> [&lt;clone id&gt;] [<b>meta</b> &lt;clone meta options&gt;] | <b>promotable</b> [&lt;clone id&gt;] [<b>meta</b> &lt;promotable meta options&gt;] | <b>group</b> &lt;group id&gt; [<b>before</b> &lt;resource id&gt; | <b>after</b> &lt;resource id&gt;] | <b>bundle</b> &lt;bundle id&gt;] [<b>--disabled</b>] [<b>--agent-validation</b>] [<b>--no-default-ops</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Create specified resource. <br/> If <b>clone</b> is used, a clone resource is created. If <b>promotable</b> is used, a promotable clone resource is created. <br/> If <b>--group</b> is specified, the resource is added to the group named. You can use <b>--before</b> or <b>--after</b> to specify the position of the added resource relatively to some resource already existing in the group. <br/> If <b>bundle</b> is specified, resource will be created inside of the specified bundle. <br/> If <b>--disabled</b> is specified, the resource is not started automatically. <br/> If <b>--agent-validation</b> is specified, resource agent validate-all action will be used to validate resource options and will prevent creating a misconfigured resource. If <b>--agent-validation</b> is not specified, the validation will be done anyway, but it will only produce warnings not preventing the resource from being created. <br/> If <b>--no-default-ops</b> is specified, only monitor operations are created for the resource and all other operations use default settings. <br/> If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resource to start and then return 0 if the resource is started, or 1 if the resource has not yet started. If 'n' is not specified it defaults to 60 minutes. <br/> Specifying <b>--future</b> switches to the new command format that changes the way clone and promotable meta options are expected to be specified. <p>Example: Create a new resource called 'VirtualIP' with IP address 192.168.0.99, netmask of 32, monitored everything 30 seconds, on eth2: <br/> pcs resource create VirtualIP ocf:heartbeat:IPaddr2 ip=192.168.0.99 cidr_netmask=32 nic=eth2 op monitor interval=30s</p> </dd> 
<dt>delete &lt;resource id|group id|bundle id|clone id&gt;... [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Deletes the specified resources, groups, bundles or clones (and all resources within the groups/bundles/clones). <p>If <b>--no-stop</b> is specified, the resources will not be stopped before their deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>remove &lt;resource id|group id|bundle id|clone id&gt;... [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Deletes the specified resources, groups, bundles or clones (and all resources within the groups/bundles/clones). <p>If <b>--no-stop</b> is specified, the resources will not be stopped before their deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>enable &lt;resource id | tag id&gt;... [<b>--wait</b>[=n]]</dt> 
<dd>Allow the cluster to start the resources. Depending on the rest of the configuration (constraints, options, failures, etc), the resources may remain stopped. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resources to start and then return 0 if the resources are started, or 1 if the resources have not yet started. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>disable &lt;resource id | tag id&gt;... [<b>--safe</b> [<b>--brief</b>] [<b>--no-strict</b>]] [<b>--simulate</b> [<b>--brief</b>]] [<b>--wait</b>[=n]]</dt> 
<dd>Attempt to stop the resources if they are running and forbid the cluster from starting them again. Depending on the rest of the configuration (constraints, options, failures, etc), the resources may remain started. <br/> If <b>--safe</b> is specified, no changes to the cluster configuration will be made if other than specified resources would be affected in any way. If <b>--brief</b> is also specified, only errors are printed. <br/> If <b>--no-strict</b> is specified, no changes to the cluster configuration will be made if other than specified resources would get stopped or demoted. Moving resources between nodes is allowed. <br/> If <b>--simulate</b> is specified, no changes to the cluster configuration will be made and the effect of the changes will be printed instead. If <b>--brief</b> is also specified, only a list of affected resources not specified in the command will be printed. <br/> If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resources to stop and then return 0 if the resources are stopped or 1 if the resources have not stopped. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>safe-disable &lt;resource id | tag id&gt;... [<b>--brief</b>] [<b>--no-strict</b>] [<b>--simulate</b> [<b>--brief</b>]] [<b>--wait</b>[=n]] [<b>--force</b>]</dt> 
<dd>Attempt to stop the resources if they are running and forbid the cluster from starting them again. Depending on the rest of the configuration (constraints, options, failures, etc), the resources may remain started. No changes to the cluster configuration will be made if other than specified resources would be affected in any way. <br/> If <b>--brief</b> is specified, only errors are printed. <br/> If <b>--no-strict</b> is specified, no changes to the cluster configuration will be made if other than specified resources would get stopped or demoted. Moving resources between nodes is allowed. <br/> If <b>--simulate</b> is specified, no changes to the cluster configuration will be made and the effect of the changes will be printed instead. If <b>--brief</b> is also specified, only a list of affected resources not specified in the command will be printed. <br/> If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resources to stop and then return 0 if the resources are stopped or 1 if the resources have not stopped. If 'n' is not specified it defaults to 60 minutes. <br/> If <b>--force</b> is specified, checks for safe disable will be skipped.</dd> 
<dt>restart &lt;resource id&gt; [node] [<b>--wait</b>=n]</dt> 
<dd>Restart the resource specified. If a node is specified and if the resource is a clone or bundle it will be restarted only on the node specified. If <b>--wait</b> is specified, then we will wait up to 'n' seconds for the resource to be restarted and return 0 if the restart was successful or 1 if it was not.</dd> 
<dt>description &lt;resource id&gt;</dt> 
<dd>This command is an alias of 'cib element description' command. <p>Get the description of a CIB element.</p> </dd> 
<dt>description &lt;resource id&gt; &lt;description text&gt;</dt> 
<dd>This command is an alias of 'cib element description' command. <p>Set a description to a CIB element. If you wish to remove a description, set it to an empty string.</p> </dd> 
<dt>debug-start &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>This command will force the specified resource to start on this node ignoring the cluster recommendations and print the output from starting the resource. Using <b>--full</b> will give more detailed output. This is mainly used for debugging resources that fail to start.</dd> 
<dt>debug-stop &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>This command will force the specified resource to stop on this node ignoring the cluster recommendations and print the output from stopping the resource. Using <b>--full</b> will give more detailed output. This is mainly used for debugging resources that fail to stop.</dd> 
<dt>debug-promote &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>This command will force the specified resource to be promoted on this node ignoring the cluster recommendations and print the output from promoting the resource. Using <b>--full</b> will give more detailed output. This is mainly used for debugging resources that fail to promote.</dd> 
<dt>debug-demote &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>This command will force the specified resource to be demoted on this node ignoring the cluster recommendations and print the output from demoting the resource. Using <b>--full</b> will give more detailed output. This is mainly used for debugging resources that fail to demote.</dd> 
<dt>debug-monitor &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>This command will force the specified resource to be monitored on this node ignoring the cluster recommendations and print the output from monitoring the resource. Using <b>--full</b> will give more detailed output. This is mainly used for debugging resources that fail to be monitored.</dd> 
<dt>move &lt;resource id&gt; [destination node] [<b>--promoted</b>] [<b>--strict</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Move the resource off the node it is currently running on. This is achieved by creating a -INFINITY location constraint to ban the node. If destination node is specified the resource will be moved to that node by creating an INFINITY location constraint to prefer the destination node. The constraint needed for moving the resource will be automatically removed once the resource is running on its new location. The command will fail in case it is not possible to verify that the resource will not be moved back after deleting the constraint. If this happens after the location constraint has been created, the constraint will be left in the configuration. <p>If <b>--strict</b> is specified, the command will also fail if other resources would be affected.</p> <p>If <b>--promoted</b> is used the scope of the command is limited to the Promoted role and promotable clone id must be used (instead of the resource id).</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resource to move and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> <p>NOTE: This command has been changed in pcs-0.11. It is equivalent to command 'resource move &lt;resource id&gt; <b>--autodelete</b>' from pcs-0.10.9. Legacy functionality of the 'resource move' command is still available as 'resource move-with-constraint &lt;resource id&gt;'.</p> <p>If you want the resource to preferably avoid running on some nodes but be able to failover to them use 'pcs constraint location avoids'.</p> </dd> 
<dt>move-with-constraint &lt;resource id&gt; [destination node] [lifetime=&lt;lifetime&gt;] [<b>--promoted</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Move the resource off the node it is currently running on by creating a -INFINITY location constraint to ban the node. If destination node is specified the resource will be moved to that node by creating an INFINITY location constraint to prefer the destination node. <p>If lifetime is specified then the constraint will expire after that time, otherwise it defaults to infinity and the constraint can be cleared manually with 'pcs resource clear' or 'pcs constraint delete'. Lifetime is expected to be specified as ISO 8601 duration (see https://en.wikipedia.org/wiki/ISO_8601#Durations).</p> <p>If <b>--promoted</b> is used the scope of the command is limited to the Promoted role and promotable clone id must be used (instead of the resource id).</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resource to move and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> <p>If you want the resource to preferably avoid running on some nodes but be able to failover to them use 'pcs constraint location avoids'.</p> </dd> 
<dt>ban &lt;resource id&gt; [node] [<b>--promoted</b>] [lifetime=&lt;lifetime&gt;] [<b>--wait</b>[=n]]</dt> 
<dd>Prevent the resource id specified from running on the node (or on the current node it is running on if no node is specified) by creating a -INFINITY location constraint. <p>If <b>--promoted</b> is used the scope of the command is limited to the Promoted role and promotable clone id must be used (instead of the resource id).</p> <p>If lifetime is specified then the constraint will expire after that time, otherwise it defaults to infinity and the constraint can be cleared manually with 'pcs resource clear' or 'pcs constraint delete'. Lifetime is expected to be specified as ISO 8601 duration (see https://en.wikipedia.org/wiki/ISO_8601#Durations).</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the resource to move and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> <p>If you want the resource to preferably avoid running on some nodes but be able to failover to them use 'pcs constraint location avoids'.</p> </dd> 
<dt>clear &lt;resource id&gt; [node] [<b>--promoted</b>] [<b>--expired</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Remove constraints created by move and/or ban on the specified resource (and node if specified). <p>If <b>--promoted</b> is used the scope of the command is limited to the Promoted role and promotable clone id must be used (instead of the resource id).</p> <p>If <b>--expired</b> is specified, only constraints with expired lifetimes will be removed.</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including starting and/or moving resources if appropriate) and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> </dd> 
<dt>standards</dt> 
<dd>List available resource agent standards supported by this installation (OCF, LSB, etc.).</dd> 
<dt>providers</dt> 
<dd>List available OCF resource agent providers.</dd> 
<dt>agents [standard[:provider]]</dt> 
<dd>List available agents optionally filtered by standard and provider.</dd> 
<dt>update &lt;resource id&gt; [resource options] [op [&lt;operation action&gt; &lt;operation options&gt;]...] [meta &lt;meta options&gt;] [<b>--agent-validation</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Add, remove or change options of specified resource, clone or multi-state resource. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>If an operation (op) is specified it will update the first found operation with the same action on the specified resource. If no operation with that action exists then a new operation will be created. (WARNING: all existing options on the updated operation will be reset if not specified.) If you want to create multiple monitor operations you should use the 'op add' &amp; 'op remove' commands.</p> <p>If meta attributes are specified they will not be validated by this command. For meta attributes validation use the 'pcs resource meta' command instead.</p> <p>If <b>--agent-validation</b> is specified, resource agent validate-all action will be used to validate resource options and will prevent creating a misconfigured resource. If <b>--agent-validation</b> is not specified, the validation will be done anyway, but it will only produce warnings not preventing the resource from being updated.</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the changes to take effect and then return 0 if the changes have been processed or 1 otherwise. If 'n' is not specified it defaults to 60 minutes.</p> </dd> 
<dt>op add &lt;resource id&gt; &lt;operation action&gt; [operation properties]</dt> 
<dd>Add operation for specified resource.</dd> 
<dt>op delete &lt;resource id&gt; &lt;operation action&gt; [&lt;operation properties&gt;...]</dt> 
<dd>Remove specified operation (note: you must specify the exact operation properties to properly remove an existing operation).</dd> 
<dt>op delete &lt;operation id&gt;</dt> 
<dd>Remove the specified operation id.</dd> 
<dt>op remove &lt;resource id&gt; &lt;operation action&gt; [&lt;operation properties&gt;...]</dt> 
<dd>Remove specified operation (note: you must specify the exact operation properties to properly remove an existing operation).</dd> 
<dt>op remove &lt;operation id&gt;</dt> 
<dd>Remove the specified operation id.</dd> 
<dt>op defaults [config] [<b>--all</b> | <b>--no-expire-check</b>] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List currently configured default values for operations. If <b>--all</b> is specified, also list expired sets of values. If <b>--full</b> is specified, also list ids. If <b>--no-expire-check</b> is specified, do not evaluate whether sets of values are expired. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>op defaults set create [&lt;set options&gt;] [meta [&lt;name&gt;=&lt;value&gt;]...] [rule [&lt;expression&gt;]]</dt> 
<dd>Create a new set of default values for resource / stonith device operations. You may specify a rule describing resources / stonith devices and / or operations to which the set applies. <p>Set options are: id, score</p> <p>Expression looks like one of the following: <br/> op &lt;operation name&gt; [interval=&lt;interval&gt;] <br/> resource [&lt;standard&gt;]:[&lt;provider&gt;]:[&lt;type&gt;] <br/> defined|not_defined &lt;node attribute&gt; <br/> &lt;node attribute&gt; lt|gt|lte|gte|eq|ne [string|integer|number|version] &lt;value&gt; <br/> date gt|lt &lt;date&gt; <br/> date in_range [&lt;date&gt;] to &lt;date&gt; <br/> date in_range &lt;date&gt; to duration &lt;duration options&gt; <br/> date-spec &lt;date-spec options&gt; <br/> &lt;expression&gt; and|or &lt;expression&gt; <br/> (&lt;expression&gt;)</p> <p>You may specify all or any of 'standard', 'provider' and 'type' in a resource expression. For example: 'resource ocf::' matches all resources of 'ocf' standard, while 'resource ::Dummy' matches all resources of 'Dummy' type regardless of their standard and provider.</p> <p>Dates are expected to conform to ISO 8601 format.</p> <p>Duration options are: years, months, weeks, days, hours, minutes, seconds. Value for these options is an integer.</p> <p>Date-spec options are: years, weekyears, months, weeks, yeardays, monthdays, weekdays, hours, minutes, seconds. Value for these options is an integer or a range written as integer-integer.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>op defaults set delete [&lt;set id&gt;]...</dt> 
<dd>Delete specified options sets.</dd> 
<dt>op defaults set remove [&lt;set id&gt;]...</dt> 
<dd>Delete specified options sets.</dd> 
<dt>op defaults set update &lt;set id&gt; [meta [&lt;name&gt;=&lt;value&gt;]...]</dt> 
<dd>Add, remove or change values in specified set of default values for resource / stonith device operations. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>op defaults update &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>Add, remove or change default values for operations. This is a simplified command useful for cases when you only manage one set of default values. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>meta &lt;resource id&gt; &lt;meta options&gt; [<b>--wait</b>[=n]]</dt> 
<dd>Add specified options to the specified resource. Meta options should be in the format of name=value, options may be removed by setting an option without a value. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the changes to take effect and then return 0 if the changes have been processed or 1 otherwise. If 'n' is not specified it defaults to 60 minutes. <br/> Example: pcs resource meta TestResource failure-timeout=50 resource-stickiness=</dd> 
<dt>group list</dt> 
<dd>Show all currently configured resource groups and their resources.</dd> 
<dt>group add &lt;group id&gt; &lt;resource id&gt; [resource id] ... [resource id] [<b>--before</b> &lt;resource id&gt; | <b>--after</b> &lt;resource id&gt;] [<b>--wait</b>[=n]]</dt> 
<dd>Add the specified resource to the group, creating the group if it does not exist. If the resource is present in another group it is moved to the new group. If the group remains empty after move, it is deleted (for cloned groups, the clone is deleted as well). The delete operation may fail in case the group is referenced within the configuration, e.g. by constraints. In that case, use 'pcs resource ungroup' command prior to moving all resources out of the group. <p>You can use <b>--before</b> or <b>--after</b> to specify the position of the added resources relatively to some resource already existing in the group. By adding resources to a group they are already in and specifying <b>--after</b> or <b>--before</b> you can move the resources in the group.</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including moving resources if appropriate) and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> </dd> 
<dt>group delete &lt;group id&gt; [resource id]... [<b>--wait</b>[=n]]</dt> 
<dd>Remove the group (note: this does not remove any resources from the cluster) or if resources are specified, remove the specified resources from the group. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including moving resources if appropriate) and the return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>group remove &lt;group id&gt; [resource id]... [<b>--wait</b>[=n]]</dt> 
<dd>Remove the group (note: this does not remove any resources from the cluster) or if resources are specified, remove the specified resources from the group. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including moving resources if appropriate) and the return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>ungroup &lt;group id&gt; [resource id]... [<b>--wait</b>[=n]]</dt> 
<dd>Remove the group (note: this does not remove any resources from the cluster) or if resources are specified, remove the specified resources from the group. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including moving resources if appropriate) and the return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>clone &lt;resource id | group id&gt; [&lt;clone id&gt;] [meta &lt;clone meta options&gt;] [<b>--wait</b>[=n]]</dt> 
<dd>Set up the specified resource or group as a clone. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including starting clone instances if appropriate) and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>promotable &lt;resource id | group id&gt; [&lt;clone id&gt;] [meta &lt;clone meta options&gt;] [<b>--wait</b>[=n]]</dt> 
<dd>Set up the specified resource or group as a promotable clone. This is an alias for 'pcs resource clone &lt;resource id&gt; promotable=true'.</dd> 
<dt>unclone &lt;clone id | resource id | group id&gt; [<b>--wait</b>[=n]]</dt> 
<dd>Remove the specified clone or the clone which contains the specified group or resource (the resource or group will not be removed). If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including stopping clone instances if appropriate) and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>bundle create &lt;bundle id&gt; container &lt;container type&gt; [&lt;container options&gt;] [network &lt;network options&gt;] [port-map &lt;port options&gt;]... [storage-map &lt;storage options&gt;]... [meta &lt;meta options&gt;] [<b>--disabled</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Create a new bundle encapsulating no resources. The bundle can be used either as it is or a resource may be put into it at any time. If <b>--disabled</b> is specified, the bundle is not started automatically. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the bundle to start and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>bundle reset &lt;bundle id&gt; [container &lt;container options&gt;] [network &lt;network options&gt;] [port-map &lt;port options&gt;]... [storage-map &lt;storage options&gt;]... [meta &lt;meta options&gt;] [<b>--disabled</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Configure specified bundle with given options. Unlike bundle update, this command resets the bundle according given options - no previous options are kept. Resources inside the bundle are kept as they are. If <b>--disabled</b> is specified, the bundle is not started automatically. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the bundle to start and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>bundle update &lt;bundle id&gt; [container &lt;container options&gt;] [network &lt;network options&gt;] [port-map (add &lt;port options&gt;) | (delete | remove &lt;id&gt;...)]... [storage-map (add &lt;storage options&gt;) | (delete | remove &lt;id&gt;...)]... [meta &lt;meta options&gt;] [<b>--wait</b>[=n]]</dt> 
<dd>Add, remove or change options of specified bundle. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>If you wish to update a resource encapsulated in the bundle, use the 'pcs resource update' command instead and specify the resource id.</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the operation to finish (including moving resources if appropriate) and then return 0 on success or 1 on error. If 'n' is not specified it defaults to 60 minutes.</p> </dd> 
<dt>manage &lt;resource id | tag id&gt;... [<b>--monitor</b>]</dt> 
<dd>Set resources listed to managed mode (default). If <b>--monitor</b> is specified, enable all monitor operations of the resources.</dd> 
<dt>unmanage &lt;resource id | tag id&gt;... [<b>--monitor</b>]</dt> 
<dd>Set resources listed to unmanaged mode. When a resource is in unmanaged mode, the cluster is not allowed to start nor stop the resource. If <b>--monitor</b> is specified, disable all monitor operations of the resources.</dd> 
<dt>defaults [config] [<b>--all</b> | <b>--no-expire-check</b>] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List currently configured default values for resources / stonith devices. If <b>--all</b> is specified, also list expired sets of values. If <b>--full</b> is specified, also list ids. If <b>--no-expire-check</b> is specified, do not evaluate whether sets of values are expired. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>defaults set create [&lt;set options&gt;] [meta [&lt;name&gt;=&lt;value&gt;]...] [rule [&lt;expression&gt;]]</dt> 
<dd>Create a new set of default values for resources / stonith devices. You may specify a rule describing resources / stonith devices to which the set applies. <p>Set options are: id, score</p> <p>Expression looks like one of the following: <br/> resource [&lt;standard&gt;]:[&lt;provider&gt;]:[&lt;type&gt;] <br/> date gt|lt &lt;date&gt; <br/> date in_range [&lt;date&gt;] to &lt;date&gt; <br/> date in_range &lt;date&gt; to duration &lt;duration options&gt; <br/> date-spec &lt;date-spec options&gt; <br/> &lt;expression&gt; and|or &lt;expression&gt; <br/> (&lt;expression&gt;)</p> <p>You may specify all or any of 'standard', 'provider' and 'type' in a resource expression. For example: 'resource ocf::' matches all resources of 'ocf' standard, while 'resource ::Dummy' matches all resources of 'Dummy' type regardless of their standard and provider.</p> <p>Dates are expected to conform to ISO 8601 format.</p> <p>Duration options are: years, months, weeks, days, hours, minutes, seconds. Value for these options is an integer.</p> <p>Date-spec options are: years, weekyears, months, weeks, yeardays, monthdays, weekdays, hours, minutes, seconds. Value for these options is an integer or a range written as integer-integer.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>defaults set delete [&lt;set id&gt;]...</dt> 
<dd>Delete specified options sets.</dd> 
<dt>defaults set remove [&lt;set id&gt;]...</dt> 
<dd>Delete specified options sets.</dd> 
<dt>defaults set update &lt;set id&gt; [meta [&lt;name&gt;=&lt;value&gt;]...]</dt> 
<dd>Add, remove or change values in specified set of default values for resources / stonith devices. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>defaults update &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>Add, remove or change default values for resources / stonith devices. This is a simplified command useful for cases when you only manage one set of default values. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>cleanup [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [operation=&lt;operation&gt; [interval=&lt;interval&gt;]] [<b>--strict</b>]</dt> 
<dd>Make the cluster forget failed operations from history of the resource / stonith device and re-detect its current state. This can be useful to purge knowledge of past failures that have since been resolved. <p>If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the clean-up applies to the whole collective resource unless <b>--strict</b> is given.</p> <p>If a resource id / stonith id is not specified then all resources / stonith devices will be cleaned up.</p> <p>If a node is not specified then resources / stonith devices on all nodes will be cleaned up.</p> </dd> 
<dt>refresh [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [<b>--strict</b>]</dt> 
<dd>Make the cluster forget the complete operation history (including failures) of the resource / stonith device and re-detect its current state. If you are interested in forgetting failed operations only, use the 'pcs resource cleanup' command. <p>If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the refresh applies to the whole collective resource unless <b>--strict</b> is given.</p> <p>If a resource id / stonith id is not specified then all resources / stonith devices will be refreshed.</p> <p>If a node is not specified then resources / stonith devices on all nodes will be refreshed.</p> </dd> 
<dt>failcount [show [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [operation=&lt;operation&gt; [interval=&lt;interval&gt;]]] [<b>--full</b>]</dt> 
<dd>Show current failcount for resources and stonith devices, optionally filtered by a resource / stonith device, node, operation and its interval. If <b>--full</b> is specified do not sum failcounts per resource / stonith device and node. Use 'pcs resource cleanup' or 'pcs resource refresh' to reset failcounts.</dd> 
<dt>relocate dry-run [resource1] [resource2] ...</dt> 
<dd>The same as 'relocate run' but has no effect on the cluster.</dd> 
<dt>relocate run [resource1] [resource2] ...</dt> 
<dd>Relocate specified resources to their preferred nodes. If no resources are specified, relocate all resources. This command calculates the preferred node for each resource while ignoring resource stickiness. Then it creates location constraints which will cause the resources to move to their preferred nodes. Once the resources have been moved the constraints are deleted automatically. Note that the preferred node is calculated based on current cluster status, constraints, location of resources and other settings and thus it might change over time.</dd> 
<dt>relocate show</dt> 
<dd>Display current status of resources and their optimal node ignoring resource stickiness.</dd> 
<dt>relocate clear</dt> 
<dd>Remove all constraints created by the 'relocate run' command.</dd> 
<dt>utilization [&lt;resource id&gt; [&lt;name&gt;=&lt;value&gt; ...]]</dt> 
<dd>Add specified utilization options to specified resource. If resource is not specified, shows utilization of all resources. If utilization options are not specified, shows utilization of specified resource. Utilization option should be in format name=value, value has to be integer. Options may be removed by setting an option without a value. Example: pcs resource utilization TestResource cpu= ram=20 For the utilization configuration to be in effect, cluster property 'placement-strategy' must be configured accordingly.</dd> 
<dt>relations &lt;resource id&gt; [<b>--full</b>]</dt> 
<dd>Display relations of a resource specified by its id with other resources in a tree structure. Supported types of resource relations are: ordering constraints, ordering set constraints, relations defined by resource hierarchy (clones, groups, bundles). If <b>--full</b> is used, more verbose output will be printed.</dd>
</dl> <h3>cluster</h3>
<dl> 
<dt>setup &lt;cluster name&gt; (&lt;node name&gt; [addr=&lt;node address&gt;]...)... [transport knet|udp|udpu [&lt;transport options&gt;] [link &lt;link options&gt;]... [compression &lt;compression options&gt;] [crypto &lt;crypto options&gt;]] [totem &lt;totem options&gt;] [quorum &lt;quorum options&gt;] [<b>--no-cluster-uuid</b>] ([<b>--enable</b>] [<b>--start</b> [<b>--wait</b>[=&lt;n&gt;]]] [<b>--no-keys-sync</b>]) | [<b>--corosync_conf</b> &lt;path&gt;]</dt> 
<dd>Create a cluster from the listed nodes and synchronize cluster configuration files to them. If <b>--corosync_conf</b> is specified, do not connect to other nodes and save corosync.conf to the specified path; see 'Local only mode' below for details. <p>Nodes are specified by their names and optionally their addresses. If no addresses are specified for a node, pcs will configure corosync to communicate with that node using an address provided in 'pcs host auth' command. Otherwise, pcs will configure corosync to communicate with the node using the specified addresses.</p> <p>Transport knet: <br/> This is the default transport. It allows configuring traffic encryption and compression as well as using multiple addresses (links) for nodes. <br/> Transport options are: ip_version, knet_pmtud_interval, link_mode <br/> Link options are: link_priority, linknumber, mcastport, ping_interval, ping_precision, ping_timeout, pong_count, transport (udp or sctp) <br/> Each 'link' followed by options sets options for one link in the order the links are defined by nodes' addresses. You can set link options for a subset of links using a linknumber. See examples below. <br/> Compression options are: level, model, threshold <br/> Crypto options are: cipher, hash, model <br/> By default, encryption is enabled with cipher=aes256 and hash=sha256. To disable encryption, set cipher=none and hash=none.</p> <p>Transports udp and udpu: <br/> These transports are limited to one address per node. They do not support traffic encryption nor compression. <br/> Transport options are: ip_version, netmtu <br/> Link options are: bindnetaddr, broadcast, mcastaddr, mcastport, ttl</p> <p>Totem and quorum can be configured regardless of used transport. <br/> Totem options are: block_unlisted_ips, consensus, downcheck, fail_recv_const, heartbeat_failures_allowed, hold, join, max_messages, max_network_delay, merge, miss_count_const, send_join, seqno_unchanged_const, token, token_coefficient, token_retransmit, token_retransmits_before_loss_const, window_size <br/> Quorum options are: auto_tie_breaker, last_man_standing, last_man_standing_window, wait_for_all</p> <p>Transports and their options, link, compression, crypto and totem options are all documented in <a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a>(5) man page; knet link options are prefixed 'knet_' there, compression options are prefixed 'knet_compression_' and crypto options are prefixed 'crypto_'. Quorum options are documented in <a href="/docs/linux/man/5-votequorum/">votequorum</a>(5) man page.</p> <p><b>--no-cluster-uuid</b> will not generate a unique ID for the cluster. <b>--enable</b> will configure the cluster to start on nodes boot. <b>--start</b> will start the cluster right after creating it. <b>--wait</b> will wait up to 'n' seconds for the cluster to start. <b>--no-keys-sync</b> will skip creating and distributing pcsd SSL certificate and key and corosync and pacemaker authkey files. Use this if you provide your own certificates and keys.</p> <p>Local only mode: <br/> By default, pcs connects to all specified nodes to verify they can be used in the new cluster and to send cluster configuration files to them. If this is not what you want, specify <b>--corosync_conf</b> option followed by a file path. Pcs will save corosync.conf to the specified file and will not connect to cluster nodes. These are the tasks that pcs skips in that case: <br/> * make sure the nodes are not running or configured to run a cluster already <br/> * make sure cluster packages are installed on all nodes and their versions are compatible <br/> * make sure there are no cluster configuration files on any node (run 'pcs cluster destroy' and remove pcs_settings.conf file on all nodes) <br/> * synchronize corosync and pacemaker authkeys, /etc/corosync/authkey and /etc/pacemaker/authkey respectively, and the corosync.conf file <br/> * authenticate the cluster nodes against each other ('pcs cluster auth' or 'pcs host auth' command) <br/> * synchronize pcsd certificates (so that pcs web UI can be used in an HA mode)</p> <p>Examples: <br/> Create a cluster with default settings: <br/> pcs cluster setup newcluster node1 node2 <br/> Create a cluster using two links: <br/> pcs cluster setup newcluster node1 addr=10.0.1.11 addr=10.0.2.11 node2 addr=10.0.1.12 addr=10.0.2.12 <br/> Set link options for all links. Link options are matched to the links in order. The first link (link 0) has sctp transport, the second link (link 1) has mcastport 55405: <br/> pcs cluster setup newcluster node1 addr=10.0.1.11 addr=10.0.2.11 node2 addr=10.0.1.12 addr=10.0.2.12 transport knet link transport=sctp link mcastport=55405 <br/> Set link options for the second and fourth links only. Link options are matched to the links based on the linknumber option (the first link is link 0): <br/> pcs cluster setup newcluster node1 addr=10.0.1.11 addr=10.0.2.11 addr=10.0.3.11 addr=10.0.4.11 node2 addr=10.0.1.12 addr=10.0.2.12 addr=10.0.3.12 addr=10.0.4.12 transport knet link linknumber=3 mcastport=55405 link linknumber=1 transport=sctp <br/> Create a cluster using udp transport with a non-default port: <br/> pcs cluster setup newcluster node1 node2 transport udp link mcastport=55405</p> </dd> 
<dt>config [show] [<b>--output-format</b> text|cmd|json] [<b>--corosync_conf</b> &lt;path&gt;]</dt> 
<dd>Show cluster configuration. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration. If <b>--corosync_conf</b> is specified, configuration file specified by &lt;path&gt; is used instead of the current cluster configuration.</dd> 
<dt>config update [transport &lt;transport options&gt;] [compression &lt;compression options&gt;] [crypto &lt;crypto options&gt;] [totem &lt;totem options&gt;] [<b>--corosync_conf</b> &lt;path&gt;]</dt> 
<dd>Update cluster configuration. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>If <b>--corosync_conf</b> is specified, update cluster configuration in a file specified by &lt;path&gt;.</p> <p>All options are documented in <a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a>(5) man page. There are different transport options for transport types. Compression and crypto options are only available for knet transport. Totem options can be set regardless of the transport type. <br/> Transport options for knet transport are: ip_version, knet_pmtud_interval, link_mode <br/> Transport options for udp and updu transports are: ip_version, netmtu <br/> Compression options are: level, model, threshold <br/> Crypto options are: cipher, hash, model <br/> Totem options are: block_unlisted_ips, consensus, downcheck, fail_recv_const, heartbeat_failures_allowed, hold, join, max_messages, max_network_delay, merge, miss_count_const, send_join, seqno_unchanged_const, token, token_coefficient, token_retransmit, token_retransmits_before_loss_const, window_size</p> </dd> 
<dt>config uuid generate [<b>--corosync_conf</b> &lt;path&gt;] [<b>--force</b>]</dt> 
<dd>Generate a new cluster UUID and distribute it to all cluster nodes. Cluster UUID is not used by the cluster stack in any way, it is provided to easily distinguish between multiple clusters in a multi-cluster environment since the cluster name does not have to be unique. <p>If <b>--corosync_conf</b> is specified, update cluster configuration in file specified by &lt;path&gt;.</p> <p>If <b>--force</b> is specified, existing UUID will be overwritten.</p> </dd> 
<dt>authkey corosync [&lt;path&gt;]</dt> 
<dd>Generate a new corosync authkey and distribute it to all cluster nodes. If &lt;path&gt; is specified, do not generate a key and use key from the file.</dd> 
<dt>start [<b>--all</b> | &lt;node&gt;... ] [<b>--wait</b>[=&lt;n&gt;]] [<b>--request-timeout</b>=&lt;seconds&gt;]</dt> 
<dd>Start a cluster on specified node(s). If no nodes are specified then start a cluster on the local node. If <b>--all</b> is specified then start a cluster on all nodes. If the cluster has many nodes then the start request may time out. In that case you should consider setting <b>--request-timeout</b> to a suitable value. If <b>--wait</b> is specified, pcs waits up to 'n' seconds for the cluster to get ready to provide services after the cluster has successfully started.</dd> 
<dt>stop [<b>--all</b> | &lt;node&gt;... ] [<b>--request-timeout</b>=&lt;seconds&gt;]</dt> 
<dd>Stop a cluster on specified node(s). If no nodes are specified then stop a cluster on the local node. If <b>--all</b> is specified then stop a cluster on all nodes. If the cluster is running resources which take long time to stop then the stop request may time out before the cluster actually stops. In that case you should consider setting <b>--request-timeout</b> to a suitable value.</dd> 
<dt>kill</dt> 
<dd>Force corosync and pacemaker daemons to stop on the local node (performs kill -9). Note that init system (e.g. systemd) can detect that cluster is not running and start it again. If you want to stop cluster on a node, run pcs cluster stop on that node.</dd> 
<dt>enable [<b>--all</b> | &lt;node&gt;... ]</dt> 
<dd>Configure cluster to run on node boot on specified node(s). If node is not specified then cluster is enabled on the local node. If <b>--all</b> is specified then cluster is enabled on all nodes.</dd> 
<dt>disable [<b>--all</b> | &lt;node&gt;... ]</dt> 
<dd>Configure cluster to not run on node boot on specified node(s). If node is not specified then cluster is disabled on the local node. If <b>--all</b> is specified then cluster is disabled on all nodes.</dd> 
<dt>auth [<b>-u</b> &lt;username&gt;] [<b>-p</b> &lt;password&gt;]</dt> 
<dd>Authenticate pcs/pcsd to pcsd on nodes configured in the local cluster.</dd> 
<dt>status</dt> 
<dd>View current cluster status (an alias of 'pcs status cluster').</dd> 
<dt>rename</dt> 
<dd>Rename configured cluster. The cluster has to be stopped to complete this operation. <p>Manual steps are needed in case the cluster uses GFS2 filesystem or DLM: <br/> for GFS2: <br/> The lock table name on each GFS2 filesystem must be updated to reflect the new name of the cluster so that the filesystems can be mounted. <br/> for DLM: <br/> The DLM cluster name in the shared volume groups metadata must be updated so that the volume groups can start.</p> </dd> 
<dt>sync</dt> 
<dd>Sync cluster configuration (files which are supported by all subcommands of this command) to all cluster nodes.</dd> 
<dt>sync corosync</dt> 
<dd>Sync corosync configuration to all nodes found from current corosync.conf file.</dd> 
<dt>cib [filename] [scope=&lt;scope&gt; | <b>--config</b>]</dt> 
<dd>Get the raw xml from the CIB (Cluster Information Base). If a filename is provided, we save the CIB to that file, otherwise the CIB is printed. Specify scope to get a specific section of the CIB. Valid values of the scope are: acls, alerts, configuration, constraints, crm_config, fencing-topology, nodes, op_defaults, resources, rsc_defaults, tags. <b>--config</b> is the same as scope=configuration. Do not specify a scope if you want to edit the saved CIB using pcs (pcs <b>-f</b> &lt;command&gt;).</dd> 
<dt>cib-push &lt;filename&gt; [<b>--wait</b>[=&lt;n&gt;]] [diff-against=&lt;filename_original&gt; | scope=&lt;scope&gt; | <b>--config</b>]</dt> 
<dd>Push the raw xml from &lt;filename&gt; to the CIB (Cluster Information Base). You can obtain the CIB by running the 'pcs cluster cib' command, which is recommended first step when you want to perform desired modifications (pcs <b>-f</b> &lt;command&gt;) for the one-off push. <br/> If diff-against is specified, pcs diffs contents of filename against contents of filename_original and pushes the result to the CIB. <br/> Specify scope to push a specific section of the CIB. Valid values of the scope are: acls, alerts, configuration, constraints, crm_config, fencing-topology, nodes, op_defaults, resources, rsc_defaults, tags. <b>--config</b> is the same as scope=configuration. Use of <b>--config</b> is recommended. Do not specify a scope if you need to push the whole CIB or be warned in the case of outdated CIB. <br/> If <b>--wait</b> is specified wait up to 'n' seconds for changes to be applied. <br/> <b>WARNING:</b> the selected scope of the CIB will be overwritten by the current content of the specified file. <p>Example: <br/> pcs cluster cib &gt; original.xml <br/> cp original.xml new.xml <br/> pcs -f new.xml constraint location apache prefers node2 <br/> pcs cluster cib-push new.xml diff-against=original.xml</p> </dd> 
<dt>cib-upgrade</dt> 
<dd>Upgrade the CIB to conform to the latest version of the document schema.</dd> 
<dt>edit [scope=&lt;scope&gt; | <b>--config</b>]</dt> 
<dd>Edit the cib in the editor specified by the $EDITOR environment variable and push out any changes upon saving. Specify scope to edit a specific section of the CIB. Valid values of the scope are: acls, alerts, configuration, constraints, crm_config, fencing-topology, nodes, op_defaults, resources, rsc_defaults, tags. <b>--config</b> is the same as scope=configuration. Use of <b>--config</b> is recommended. Do not specify a scope if you need to edit the whole CIB or be warned in the case of outdated CIB.</dd> 
<dt>node add &lt;node name&gt; [addr=&lt;node address&gt;]... [watchdog=&lt;watchdog path&gt;] [device=&lt;SBD device path&gt;]... [<b>--start</b> [<b>--wait</b>[=&lt;n&gt;]]] [<b>--enable</b><b>] [</b><b>--no-watchdog-validation</b>]</dt> 
<dd>Add the node to the cluster and synchronize all relevant configuration files to the new node. This command can only be run on an existing cluster node. <p>The new node is specified by its name and optionally its addresses. If no addresses are specified for the node, pcs will configure corosync to communicate with the node using an address provided in 'pcs host auth' command. Otherwise, pcs will configure corosync to communicate with the node using the specified addresses.</p> <p>Use 'watchdog' to specify a path to a watchdog on the new node, when SBD is enabled in the cluster. If SBD is configured with shared storage, use 'device' to specify path to shared device(s) on the new node.</p> <p>If <b>--start</b> is specified also start cluster on the new node, if <b>--wait</b> is specified wait up to 'n' seconds for the new node to start. If <b>--enable</b> is specified configure cluster to start on the new node on boot. If <b>--no-watchdog-validation</b> is specified, validation of watchdog will be skipped.</p> <p><b>WARNING: By default, it is tested whether the specified watchdog is supported. This may cause a restart of the system when a watchdog with no-way-out-feature enabled is present. Use --no-watchdog-validation to skip watchdog validation.</b></p> </dd> 
<dt>node delete &lt;node name&gt; [&lt;node name&gt;]...</dt> 
<dd>Shutdown specified nodes and remove them from the cluster.</dd> 
<dt>node remove &lt;node name&gt; [&lt;node name&gt;]...</dt> 
<dd>Shutdown specified nodes and remove them from the cluster.</dd> 
<dt>node add-remote &lt;node name&gt; [&lt;node address&gt;] [options] [op &lt;operation action&gt; &lt;operation options&gt; [&lt;operation action&gt; &lt;operation options&gt;]...] [meta &lt;meta options&gt;] [<b>--wait</b>[=&lt;n&gt;]]</dt> 
<dd>Add the node to the cluster as a remote node. Sync all relevant configuration files to the new node. Start the node and configure it to start the cluster on boot. Options are port and reconnect_interval. Operations and meta belong to an underlying connection resource (ocf:pacemaker:remote). If node address is not specified for the node, pcs will configure pacemaker to communicate with the node using an address provided in 'pcs host auth' command. Otherwise, pcs will configure pacemaker to communicate with the node using the specified addresses. If <b>--wait</b> is specified, wait up to 'n' seconds for the node to start.</dd> 
<dt>node delete-remote &lt;node identifier&gt; [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Shutdown specified remote node and remove it from the cluster. The node-identifier can be the name of the node or the address of the node. <p>If <b>--no-stop</b> is specified, the resource representing the remote node will not be stopped before its deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>node remove-remote &lt;node identifier&gt; [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Shutdown specified remote node and remove it from the cluster. The node-identifier can be the name of the node or the address of the node. <p>If <b>--no-stop</b> is specified, the resource representing the remote node will not be stopped before its deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>node add-guest &lt;node name&gt; &lt;resource id&gt; [options] [<b>--wait</b>[=&lt;n&gt;]]</dt> 
<dd>Make the specified resource a guest node resource. Sync all relevant configuration files to the new node. Start the node and configure it to start the cluster on boot. Options are remote-addr, remote-port and remote-connect-timeout. If remote-addr is not specified for the node, pcs will configure pacemaker to communicate with the node using an address provided in 'pcs host auth' command. Otherwise, pcs will configure pacemaker to communicate with the node using the specified addresses. If <b>--wait</b> is specified, wait up to 'n' seconds for the node to start.</dd> 
<dt>node delete-guest &lt;node identifier&gt;</dt> 
<dd>Shutdown specified guest node and remove it from the cluster. The node-identifier can be the name of the node or the address of the node or id of the resource that is used as the guest node.</dd> 
<dt>node remove-guest &lt;node identifier&gt;</dt> 
<dd>Shutdown specified guest node and remove it from the cluster. The node-identifier can be the name of the node or the address of the node or id of the resource that is used as the guest node.</dd> 
<dt>node clear &lt;node name&gt;</dt> 
<dd>Remove specified node from various cluster caches. Use this if a removed node is still considered by the cluster to be a member of the cluster.</dd> 
<dt>link add &lt;node_name&gt;=&lt;node_address&gt;... [options &lt;link options&gt;]</dt> 
<dd>Add a corosync link. One address must be specified for each cluster node. If no linknumber is specified, pcs will use the lowest available linknumber. <br/> Link options (documented in <a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a>(5) man page) are: link_priority, linknumber, mcastport, ping_interval, ping_precision, ping_timeout, pong_count, transport (udp or sctp)</dd> 
<dt>link delete &lt;linknumber&gt; [&lt;linknumber&gt;]...</dt> 
<dd>Remove specified corosync links.</dd> 
<dt>link remove &lt;linknumber&gt; [&lt;linknumber&gt;]...</dt> 
<dd>Remove specified corosync links.</dd> 
<dt>link update &lt;linknumber&gt; [&lt;node_name&gt;=&lt;node_address&gt;...] [options &lt;link options&gt;]</dt> 
<dd>Add, remove or change node addresses / link options of an existing corosync link. Use this if you cannot add / remove links which is the preferred way. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <br/> Link options (documented in <a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a>(5) man page) are: <br/> for knet transport: link_priority, mcastport, ping_interval, ping_precision, ping_timeout, pong_count, transport (udp or sctp) <br/> for udp and udpu transports: bindnetaddr, broadcast, mcastaddr, mcastport, ttl</dd> 
<dt>uidgid</dt> 
<dd>List the current configured uids and gids of users allowed to connect to corosync.</dd> 
<dt>uidgid add [uid=&lt;uid&gt;] [gid=&lt;gid&gt;]</dt> 
<dd>Add the specified uid and/or gid to the list of users/groups allowed to connect to corosync.</dd> 
<dt>uidgid delete [uid=&lt;uid&gt;] [gid=&lt;gid&gt;]</dt> 
<dd>Remove the specified uid and/or gid from the list of users/groups allowed to connect to corosync.</dd> 
<dt>uidgid remove [uid=&lt;uid&gt;] [gid=&lt;gid&gt;]</dt> 
<dd>Remove the specified uid and/or gid from the list of users/groups allowed to connect to corosync.</dd> 
<dt>corosync [node]</dt> 
<dd>Get the corosync.conf from the specified node or from the current node if node not specified.</dd> 
<dt>reload corosync</dt> 
<dd>Reload the corosync configuration on the current node.</dd> 
<dt>destroy [<b>--all</b>] [<b>--yes</b>]</dt> 
<dd>Permanently destroy the cluster on the current node, killing all cluster processes and removing all cluster configuration files. Using <b>--all</b> will attempt to destroy the cluster on all nodes in the local cluster. <p><b>WARNING:</b> This command permanently removes any cluster configuration that has been created. It is recommended to run 'pcs cluster stop' before destroying the cluster. To prevent accidental running of this command, <b>--yes</b> or interactive user response is required in order to proceed.</p> </dd> 
<dt>verify [<b>--full</b>] [<b>-f</b> &lt;filename&gt;]</dt> 
<dd>Checks the pacemaker configuration (CIB) for syntax and common conceptual errors. If no filename is specified the check is performed on the currently running cluster. If <b>--full</b> is used more verbose output will be printed.</dd> 
<dt>report [<b>--from</b> &quot;YYYY-M-D H:M:S&quot; [<b>--to</b> &quot;YYYY-M-D H:M:S&quot;]] &lt;dest&gt; [<b>--overwrite]</b></dt> 
<dd>Create a tarball containing everything needed when reporting cluster problems. If <b>--from</b> and <b>--to</b> are not used, the report will include the past 24 hours. No existing files will be overwritten, unless <b>--overwrite</b> is specified.</dd>
</dl> <h3>stonith</h3>
<dl> 
<dt>[status [&lt;resource id | tag id&gt;] [node=&lt;node&gt;] [<b>--hide-inactive</b>]]</dt> 
<dd>Show status of all currently configured stonith devices. If <b>--hide-inactive</b> is specified, only show active stonith devices. If a resource or tag id is specified, only show status of the specified resource or resources in the specified tag. If node is specified, only show status of resources configured for the specified node.</dd> 
<dt>config [<b>--output-format</b> text|cmd|json] [&lt;stonith id&gt;]...</dt> 
<dd>Show options of all currently configured stonith devices or if stonith device ids are specified show the options for the specified stonith device ids. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration. <p>Note: The 'json' output format does not include fencing levels. Use 'pcs stonith level config --output-format=json' to get fencing levels.</p> </dd> 
<dt>list [filter] [<b>--nodesc</b>]</dt> 
<dd>Show list of all available stonith agents (if filter is provided then only stonith agents matching the filter will be shown). If <b>--nodesc</b> is used then descriptions of stonith agents are not printed.</dd> 
<dt>describe &lt;stonith agent&gt; [<b>--full</b>]</dt> 
<dd>Show options for specified stonith agent. If <b>--full</b> is specified, all options including advanced and deprecated ones are shown.</dd> 
<dt>create &lt;stonith id&gt; &lt;stonith device type&gt; [stonith device options] [op &lt;operation action&gt; &lt;operation options&gt; [&lt;operation action&gt; &lt;operation options&gt;]...] [meta &lt;meta options&gt;] [<b>--disabled</b>] [<b>--agent-validation</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Create stonith device with specified type and options. <br/> If<b>--disabled</b> is specified the stonith device is not used. <br/> If <b>--agent-validation</b> is specified, stonith agent validate-all action will be used to validate stonith device options and will prevent creating a misconfigured stonith device. If <b>--agent-validation</b> is not specified, the validation will be done anyway, but it will only produce warnings not preventing the stonith device from being created. <br/> If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the stonith device to start and then return 0 if the stonith device is started, or 1 if the stonith device has not yet started. If 'n' is not specified it defaults to 60 minutes. <p>Example: Create a device for nodes node1 and node2 <br/> pcs stonith create MyFence fence_virt pcmk_host_list=node1,node2 <br/> Example: Use port p1 for node n1 and ports p2 and p3 for node n2 <br/> pcs stonith create MyFence fence_virt 'pcmk_host_map=n1:p1;n2:p2,p3'</p> </dd> 
<dt>update &lt;stonith id&gt; [stonith options] [op [&lt;operation action&gt; &lt;operation options&gt;]...] [meta &lt;meta options&gt;] [<b>--agent-validation</b>] [<b>--wait</b>[=n]]</dt> 
<dd>Add, remove or change options of specified stonith device. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. <p>If an operation (op) is specified it will update the first found operation with the same action on the specified stonith device. If no operation with that action exists then a new operation will be created. (WARNING: all existing options on the updated operation will be reset if not specified.) If you want to create multiple monitor operations you should use the 'op add' &amp; 'op remove' commands.</p> <p>If meta attributes are specified they will not be validated by this command. For meta attributes validation use the 'pcs stonith meta' command instead.</p> <p>If <b>--agent-validation</b> is specified, stonith agent validate-all action will be used to validate stonith device options and will prevent creating a misconfigured stonith device. If <b>--agent-validation</b> is not specified, the validation will be done anyway, but it will only produce warnings not preventing the stonith device from being updated.</p> <p>If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the changes to take effect and then return 0 if the changes have been processed or 1 otherwise. If 'n' is not specified it defaults to 60 minutes.</p> </dd> 
<dt>update-scsi-devices &lt;stonith id&gt; (set &lt;device-path&gt; [&lt;device-path&gt;...]) | (add &lt;device-path&gt; [&lt;device-path&gt;...] delete|remove &lt;device-path&gt; [&lt;device-path&gt;...] )</dt> 
<dd>Update scsi fencing devices without affecting other resources. You must specify either list of set devices or at least one device for add or delete/remove devices. Stonith resource must be running on one cluster node. Each device will be unfenced on each cluster node running cluster. Supported fence agents: fence_scsi, fence_mpath.</dd> 
<dt>delete &lt;stonith id&gt;...</dt> 
<dd>Remove stonith resources from configuration.</dd> 
<dt>remove &lt;stonith id&gt;...</dt> 
<dd>Remove stonith resources from configuration.</dd> 
<dt>description &lt;stonith id&gt;</dt> 
<dd>This command is an alias of 'cib element description' command. <p>Get the description of a CIB element.</p> </dd> 
<dt>description &lt;stonith id&gt; &lt;description text&gt;</dt> 
<dd>This command is an alias of 'cib element description' command. <p>Set a description to a CIB element. If you wish to remove a description, set it to an empty string.</p> </dd> 
<dt>op add &lt;stonith id&gt; &lt;operation action&gt; [operation properties]</dt> 
<dd>Add operation for specified stonith device.</dd> 
<dt>op delete &lt;stonith id&gt; &lt;operation action&gt; [&lt;operation properties&gt;...]</dt> 
<dd>Remove specified operation (note: you must specify the exact operation properties to properly remove an existing operation).</dd> 
<dt>op delete &lt;operation id&gt;</dt> 
<dd>Remove the specified operation id.</dd> 
<dt>op remove &lt;stonith id&gt; &lt;operation action&gt; [&lt;operation properties&gt;...]</dt> 
<dd>Remove specified operation (note: you must specify the exact operation properties to properly remove an existing operation).</dd> 
<dt>op remove &lt;operation id&gt;</dt> 
<dd>Remove the specified operation id.</dd> 
<dt>op defaults [config] [<b>--all</b> | <b>--no-expire-check</b>] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>This command is an alias of 'resource op defaults [config]' command. <p>List currently configured default values for operations. If <b>--all</b> is specified, also list expired sets of values. If <b>--full</b> is specified, also list ids. If <b>--no-expire-check</b> is specified, do not evaluate whether sets of values are expired. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</p> </dd> 
<dt>op defaults set create [&lt;set options&gt;] [meta [&lt;name&gt;=&lt;value&gt;]...] [rule [&lt;expression&gt;]]</dt> 
<dd>This command is an alias of 'resource op defaults set create' command. <p>Create a new set of default values for resource / stonith device operations. You may specify a rule describing resources / stonith devices and / or operations to which the set applies.</p> <p>Set options are: id, score</p> <p>Expression looks like one of the following: <br/> op &lt;operation name&gt; [interval=&lt;interval&gt;] <br/> resource [&lt;standard&gt;]:[&lt;provider&gt;]:[&lt;type&gt;] <br/> defined|not_defined &lt;node attribute&gt; <br/> &lt;node attribute&gt; lt|gt|lte|gte|eq|ne [string|integer|number|version] &lt;value&gt; <br/> date gt|lt &lt;date&gt; <br/> date in_range [&lt;date&gt;] to &lt;date&gt; <br/> date in_range &lt;date&gt; to duration &lt;duration options&gt; <br/> date-spec &lt;date-spec options&gt; <br/> &lt;expression&gt; and|or &lt;expression&gt; <br/> (&lt;expression&gt;)</p> <p>You may specify all or any of 'standard', 'provider' and 'type' in a resource expression. For example: 'resource ocf::' matches all resources of 'ocf' standard, while 'resource ::Dummy' matches all resources of 'Dummy' type regardless of their standard and provider.</p> <p>Dates are expected to conform to ISO 8601 format.</p> <p>Duration options are: years, months, weeks, days, hours, minutes, seconds. Value for these options is an integer.</p> <p>Date-spec options are: years, weekyears, months, weeks, yeardays, monthdays, weekdays, hours, minutes, seconds. Value for these options is an integer or a range written as integer-integer.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>op defaults set delete [&lt;set id&gt;]...</dt> 
<dd>This command is an alias of 'resource op defaults set delete' command. <p>Delete specified options sets.</p> </dd> 
<dt>op defaults set remove [&lt;set id&gt;]...</dt> 
<dd>This command is an alias of 'resource op defaults set delete' command. <p>Delete specified options sets.</p> </dd> 
<dt>op defaults set update &lt;set id&gt; [meta [&lt;name&gt;=&lt;value&gt;]...]</dt> 
<dd>This command is an alias of 'resource op defaults set update' command. <p>Add, remove or change values in specified set of default values for resource / stonith device operations. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>op defaults update &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This command is an alias of 'resource op defaults update' command. <p>Add, remove or change default values for operations. This is a simplified command useful for cases when you only manage one set of default values. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>meta &lt;stonith id&gt; &lt;meta options&gt; [<b>--wait</b>[=n]]</dt> 
<dd>Add specified options to the specified stonith device. Meta options should be in the format of name=value, options may be removed by setting an option without a value. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the changes to take effect and then return 0 if the changes have been processed or 1 otherwise. If 'n' is not specified it defaults to 60 minutes. <p>Example: pcs stonith meta test_stonith failure-timeout=50 resource-stickiness=</p> </dd> 
<dt>defaults [config] [<b>--all</b> | <b>--no-expire-check</b>] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>This command is an alias of 'resource defaults [config]' command. <p>List currently configured default values for resources / stonith devices. If <b>--all</b> is specified, also list expired sets of values. If <b>--full</b> is specified, also list ids. If <b>--no-expire-check</b> is specified, do not evaluate whether sets of values are expired. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</p> </dd> 
<dt>defaults set create [&lt;set options&gt;] [meta [&lt;name&gt;=&lt;value&gt;]...] [rule [&lt;expression&gt;]]</dt> 
<dd>This command is an alias of 'resource defaults set create' command. <p>Create a new set of default values for resources / stonith devices. You may specify a rule describing resources / stonith devices to which the set applies.</p> <p>Set options are: id, score</p> <p>Expression looks like one of the following: <br/> resource [&lt;standard&gt;]:[&lt;provider&gt;]:[&lt;type&gt;] <br/> date gt|lt &lt;date&gt; <br/> date in_range [&lt;date&gt;] to &lt;date&gt; <br/> date in_range &lt;date&gt; to duration &lt;duration options&gt; <br/> date-spec &lt;date-spec options&gt; <br/> &lt;expression&gt; and|or &lt;expression&gt; <br/> (&lt;expression&gt;)</p> <p>You may specify all or any of 'standard', 'provider' and 'type' in a resource expression. For example: 'resource ocf::' matches all resources of 'ocf' standard, while 'resource ::Dummy' matches all resources of 'Dummy' type regardless of their standard and provider.</p> <p>Dates are expected to conform to ISO 8601 format.</p> <p>Duration options are: years, months, weeks, days, hours, minutes, seconds. Value for these options is an integer.</p> <p>Date-spec options are: years, weekyears, months, weeks, yeardays, monthdays, weekdays, hours, minutes, seconds. Value for these options is an integer or a range written as integer-integer.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>defaults set delete [&lt;set id&gt;]...</dt> 
<dd>This command is an alias of 'resource defaults set delete' command. <p>Delete specified options sets.</p> </dd> 
<dt>defaults set remove [&lt;set id&gt;]...</dt> 
<dd>This command is an alias of 'resource defaults set delete' command. <p>Delete specified options sets.</p> </dd> 
<dt>defaults set update &lt;set id&gt; [meta [&lt;name&gt;=&lt;value&gt;]...]</dt> 
<dd>This command is an alias of 'resource defaults set update' command. <p>Add, remove or change values in specified set of default values for resources / stonith devices. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>defaults update &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This command is an alias of 'resource defaults update' command. <p>Add, remove or change default values for resources / stonith devices. This is a simplified command useful for cases when you only manage one set of default values. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</p> <p>NOTE: Defaults do not apply to resources / stonith devices which override them with their own defined values.</p> </dd> 
<dt>cleanup [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [operation=&lt;operation&gt; [interval=&lt;interval&gt;]] [<b>--strict</b>]</dt> 
<dd>This command is an alias of 'resource cleanup' command. <p>Make the cluster forget failed operations from history of the resource / stonith device and re-detect its current state. This can be useful to purge knowledge of past failures that have since been resolved.</p> <p>If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the clean-up applies to the whole collective resource unless <b>--strict</b> is given.</p> <p>If a resource id / stonith id is not specified then all resources / stonith devices will be cleaned up.</p> <p>If a node is not specified then resources / stonith devices on all nodes will be cleaned up.</p> </dd> 
<dt>refresh [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [<b>--strict</b>]</dt> 
<dd>This command is an alias of 'resource refresh' command. <p>Make the cluster forget the complete operation history (including failures) of the resource / stonith device and re-detect its current state. If you are interested in forgetting failed operations only, use the 'pcs resource cleanup' command.</p> <p>If the named resource is part of a group, or one numbered instance of a clone or bundled resource, the refresh applies to the whole collective resource unless <b>--strict</b> is given.</p> <p>If a resource id / stonith id is not specified then all resources / stonith devices will be refreshed.</p> <p>If a node is not specified then resources / stonith devices on all nodes will be refreshed.</p> </dd> 
<dt>failcount [show [&lt;resource id | stonith id&gt;] [node=&lt;node&gt;] [operation=&lt;operation&gt; [interval=&lt;interval&gt;]]] [<b>--full</b>]</dt> 
<dd>This command is an alias of 'resource failcount show' command. <p>Show current failcount for resources and stonith devices, optionally filtered by a resource / stonith device, node, operation and its interval. If <b>--full</b> is specified do not sum failcounts per resource / stonith device and node. Use 'pcs resource cleanup' or 'pcs resource refresh' to reset failcounts.</p> </dd> 
<dt>enable &lt;stonith id&gt;... [<b>--wait[=n]</b>]</dt> 
<dd>Allow the cluster to use the stonith devices. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the stonith devices to start and then return 0 if the stonith devices are started, or 1 if the stonith devices have not yet started. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>disable &lt;stonith id&gt;... [<b>--wait[=n]</b>]</dt> 
<dd>Attempt to stop the stonith devices if they are running and disallow the cluster to use them. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the stonith devices to stop and then return 0 if the stonith devices are stopped or 1 if the stonith devices have not stopped. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>level [config] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>Lists all of the fencing levels currently configured. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>level add &lt;level&gt; &lt;target&gt; &lt;stonith id&gt; [&lt;stonith id&gt;...] [id=&lt;level id&gt;]</dt> 
<dd>Add the fencing level for the specified target with the list of stonith devices to attempt for that target at that level. Fence levels are attempted in numerical order (starting with 1). If a level succeeds (meaning all devices are successfully fenced in that level) then no other levels are tried, and the target is considered fenced. Target may be a node name &lt;node_name&gt; or %&lt;node_name&gt; or node%&lt;node_name&gt;, a node name regular expression regexp%&lt;node_pattern&gt; or a node attribute value attrib%&lt;name&gt;=&lt;value&gt;. Id for the fencing level will be generated if not specified by the id option.</dd> 
<dt>level delete &lt;level&gt; [target &lt;target&gt;] [stonith &lt;stonith id&gt;...]</dt> 
<dd>Removes the fence level for the level, target and/or devices specified. If no target or devices are specified then the fence level is removed. Target may be a node name &lt;node_name&gt; or %&lt;node_name&gt; or node%&lt;node_name&gt;, a node name regular expression regexp%&lt;node_pattern&gt; or a node attribute value attrib%&lt;name&gt;=&lt;value&gt;.</dd> 
<dt>level remove &lt;level&gt; [target &lt;target&gt;] [stonith &lt;stonith id&gt;...]</dt> 
<dd>Removes the fence level for the level, target and/or devices specified. If no target or devices are specified then the fence level is removed. Target may be a node name &lt;node_name&gt; or %&lt;node_name&gt; or node%&lt;node_name&gt;, a node name regular expression regexp%&lt;node_pattern&gt; or a node attribute value attrib%&lt;name&gt;=&lt;value&gt;.</dd> 
<dt>level clear [target &lt;target&gt; | stonith &lt;stonith id&gt;...]</dt> 
<dd>Clears the fence levels on the target (or stonith id) specified or clears all fence levels if a target/stonith id is not specified. Target may be a node name &lt;node_name&gt; or %&lt;node_name&gt; or node%&lt;node_name&gt;, a node name regular expression regexp%&lt;node_pattern&gt; or a node attribute value attrib%&lt;name&gt;=&lt;value&gt;. Example: pcs stonith level clear stonith dev_a dev_b</dd> 
<dt>level verify</dt> 
<dd>Verifies all fence devices and nodes specified in fence levels exist.</dd> 
<dt>fence &lt;node&gt; [<b>--off</b>]</dt> 
<dd>Fence the node specified (if <b>--off</b> is specified, use the 'off' API call to stonith which will turn the node off instead of rebooting it).</dd> 
<dt>confirm &lt;node&gt; [<b>--yes</b>]</dt> 
<dd>Confirm to the cluster that the specified node is powered off. This allows the cluster to recover from a situation where no stonith device is able to fence the node. This command should <b>ONLY</b> be used after manually ensuring that the node is powered off and has no access to shared resources. <p><b>WARNING: If this node is not actually powered off or it does have access to shared resources, data corruption/cluster failure can occur. To prevent accidental running of this command, <b>--yes</b> or interactive user response is required in order to proceed.</b></p> <p>NOTE: It is not checked if the specified node exists in the cluster in order to be able to work with nodes not visible from the local cluster partition.</p> </dd> 
<dt>history [show [&lt;node&gt;]]</dt> 
<dd>Show fencing history for the specified node or all nodes if no node specified.</dd> 
<dt>history cleanup [&lt;node&gt;]</dt> 
<dd>Cleanup fence history of the specified node or all nodes if no node specified.</dd> 
<dt>history update</dt> 
<dd>Update fence history from all nodes.</dd> 
<dt>sbd enable [watchdog=&lt;path&gt;[@&lt;node&gt;]]... [device=&lt;path&gt;[@&lt;node&gt;]]... [&lt;SBD_OPTION&gt;=&lt;value&gt;]... [<b>--no-watchdog-validation</b>]</dt> 
<dd>Enable SBD in cluster. Default path for watchdog device is /dev/watchdog. Allowed SBD options: SBD_WATCHDOG_TIMEOUT (default: 5), SBD_DELAY_START (default: no), SBD_STARTMODE (default: always) and SBD_TIMEOUT_ACTION. SBD options are documented in sbd(8) man page. It is possible to specify up to 3 devices per node. If <b>--no-watchdog-validation</b> is specified, validation of watchdogs will be skipped. <p><b>WARNING: Cluster has to be restarted in order to apply these changes.</b></p> <p><b>WARNING: By default, it is tested whether the specified watchdog is supported. This may cause a restart of the system when a watchdog with no-way-out-feature enabled is present. Use --no-watchdog-validation to skip watchdog validation.</b></p> <p>Example of enabling SBD in cluster with watchdogs on node1 will be /dev/watchdog2, on node2 /dev/watchdog1, /dev/watchdog0 on all other nodes, device /dev/sdb on node1, device /dev/sda on all other nodes and watchdog timeout will bet set to 10 seconds:</p> <p>pcs stonith sbd enable watchdog=/dev/watchdog2@node1 watchdog=/dev/watchdog1@node2 watchdog=/dev/watchdog0 device=/dev/sdb@node1 device=/dev/sda SBD_WATCHDOG_TIMEOUT=10</p>  </dd> 
<dt>sbd disable</dt> 
<dd>Disable SBD in cluster. <p><b>WARNING: Cluster has to be restarted in order to apply these changes.</b></p> </dd> 
<dt>sbd device setup device=&lt;path&gt; [device=&lt;path&gt;]... [watchdog-timeout=&lt;integer&gt;] [allocate-timeout=&lt;integer&gt;] [loop-timeout=&lt;integer&gt;] [msgwait-timeout=&lt;integer&gt;] [<b>--yes</b>]</dt> 
<dd>Initialize SBD structures on device(s) with specified timeouts. <p><b>WARNING: All content on the specified device(s) will be overwritten.</b> To prevent accidental running of this command, <b>--yes</b> or interactive user response is required in order to proceed.</p> </dd> 
<dt>sbd device message &lt;device-path&gt; &lt;node&gt; &lt;message-type&gt;</dt> 
<dd>Manually set a message of the specified type on the device for the node. Possible message types (they are documented in sbd(8) man page): test, reset, off, crashdump, exit, clear</dd> 
<dt>sbd status [<b>--full</b>]</dt> 
<dd>Show status of SBD services in cluster and local device(s) configured. If <b>--full</b> is specified, also dump of SBD headers on device(s) will be shown.</dd> 
<dt>sbd config</dt> 
<dd>Show SBD configuration in cluster.  </dd> 
<dt>sbd watchdog list</dt> 
<dd>Show all available watchdog devices on the local node. <p><b>WARNING: Listing available watchdogs may cause a restart of the system when a watchdog with no-way-out-feature enabled is present.</b></p>  </dd> 
<dt>sbd watchdog test [&lt;watchdog-path&gt;] [<b>--yes</b>]</dt> 
<dd>This operation is expected to force-reboot the local system without following any shutdown procedures using a watchdog. If no watchdog is specified, available watchdog will be used if only one watchdog device is available on the local system. To prevent accidental running of this command, <b>--yes</b> or interactive user response is required in order to proceed.  </dd>
</dl> <h3>acl</h3>
<dl> 
<dt>[config]</dt> 
<dd>List all current access control lists.</dd> 
<dt>enable</dt> 
<dd>Enable access control lists.</dd> 
<dt>disable</dt> 
<dd>Disable access control lists.</dd> 
<dt>role create &lt;role id&gt; [description=&lt;description&gt;] [((read | write | deny) (xpath &lt;query&gt; | id &lt;id&gt;))...]</dt> 
<dd>Create a role with the id and (optional) description specified. Each role can also have an unlimited number of permissions (read/write/deny) applied to either an xpath query or the id of a specific element in the cib. <br/> Permissions are applied to the selected XML element's entire XML subtree (all elements enclosed within it). Write permission grants the ability to create, modify, or remove the element and its subtree, and also the ability to create any &quot;scaffolding&quot; elements (enclosing elements that do not have attributes other than an ID). Permissions for more specific matches (more deeply nested elements) take precedence over more general ones. If multiple permissions are configured for the same match (for example, in different roles applied to the same user), any deny permission takes precedence, then write, then lastly read. <br/> An xpath may include an attribute expression to select only elements that match the expression, but the permission still applies to the entire element (and its subtree), not to the attribute alone. For example, using the xpath &quot;//*[@name]&quot; to give write permission would allow changes to the entirety of all elements that have a &quot;name&quot; attribute and everything enclosed by those elements. There is no way currently to give permissions for just one attribute of an element. That is to say, you can not define an ACL that allows someone to read just the dc-uuid attribute of the cib tag - that would select the cib element and give read access to the entire CIB.</dd> 
<dt>role delete &lt;role id&gt;</dt> 
<dd>Delete the role specified and remove it from any users/groups it was assigned to.</dd> 
<dt>role remove &lt;role id&gt;</dt> 
<dd>Delete the role specified and remove it from any users/groups it was assigned to.</dd> 
<dt>role assign &lt;role id&gt; [to] user|group &lt;username/group&gt;</dt> 
<dd>Assign a role to a user or group already created with 'pcs acl user|group create'.</dd> 
<dt>role unassign &lt;role id&gt; [from] user|group &lt;username/group&gt;</dt> 
<dd>Remove a role from the specified user or group.</dd> 
<dt>user create &lt;username&gt; [&lt;role id&gt;]...</dt> 
<dd>Create an ACL for the user specified and assign roles to the user.</dd> 
<dt>user delete &lt;username&gt;</dt> 
<dd>Remove the user specified (and roles assigned will be unassigned for the specified user).</dd> 
<dt>user remove &lt;username&gt;</dt> 
<dd>Remove the user specified (and roles assigned will be unassigned for the specified user).</dd> 
<dt>group create &lt;group&gt; [&lt;role id&gt;]...</dt> 
<dd>Create an ACL for the group specified and assign roles to the group.</dd> 
<dt>group delete &lt;group&gt;</dt> 
<dd>Remove the group specified (and roles assigned will be unassigned for the specified group).</dd> 
<dt>group remove &lt;group&gt;</dt> 
<dd>Remove the group specified (and roles assigned will be unassigned for the specified group).</dd> 
<dt>permission add &lt;role id&gt; ((read | write | deny) (xpath &lt;query&gt; | id &lt;id&gt;))...</dt> 
<dd>Add the listed permissions to the role specified. Permissions are applied to either an xpath query or the id of a specific element in the CIB. <br/> Permissions are applied to the selected XML element's entire XML subtree (all elements enclosed within it). Write permission grants the ability to create, modify, or remove the element and its subtree, and also the ability to create any &quot;scaffolding&quot; elements (enclosing elements that do not have attributes other than an ID). Permissions for more specific matches (more deeply nested elements) take precedence over more general ones. If multiple permissions are configured for the same match (for example, in different roles applied to the same user), any deny permission takes precedence, then write, then lastly read. <br/> An xpath may include an attribute expression to select only elements that match the expression, but the permission still applies to the entire element (and its subtree), not to the attribute alone. For example, using the xpath &quot;//*[@name]&quot; to give write permission would allow changes to the entirety of all elements that have a &quot;name&quot; attribute and everything enclosed by those elements. There is no way currently to give permissions for just one attribute of an element. That is to say, you can not define an ACL that allows someone to read just the dc-uuid attribute of the cib tag - that would select the cib element and give read access to the entire CIB.</dd> 
<dt>permission delete &lt;permission id&gt;</dt> 
<dd>Remove the permission id specified (permission id's are listed in parenthesis after permissions in 'pcs acl' output).</dd> 
<dt>permission remove &lt;permission id&gt;</dt> 
<dd>Remove the permission id specified (permission id's are listed in parenthesis after permissions in 'pcs acl' output).</dd>
</dl> <h3>property</h3>
<dl> 
<dt>[config [&lt;property&gt;... | <b>--all</b> | <b>--defaults</b> | (<b>--output-format</b> text|cmd|json)]] | [<b>--all</b> | <b>--defaults</b> | (<b>--output-format</b> text|cmd|json)]</dt> 
<dd>List property settings (default: lists configured properties). If <b>--defaults</b> is specified will show all property defaults, if <b>--all</b> is specified, current configured properties will be shown with unset properties and their defaults. See 'pcs property describe' for a description of the properties. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>defaults [&lt;property&gt;...] | [<b>--full</b>]</dt> 
<dd>List all property defaults or only defaults for specified properties. If <b>--full</b> is specified, all properties defaults including advanced are shown.  </dd> 
<dt>describe [&lt;property&gt;...] [<b>--output-format text|json</b>] [<b>--full</b>]</dt> 
<dd>Show cluster properties. There are 2 formats of output available: 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'json' is a machine oriented output of the configuration. If <b>--full</b> is specified, all properties descriptions including advanced are shown.</dd> 
<dt>set &lt;property&gt;=[&lt;value&gt;] ... [<b>--force</b>]</dt> 
<dd>Set specific pacemaker properties (if the value is blank then the property is removed from the configuration). If a property is not recognized by pcs the property will not be created unless the <b>--force</b> is used. See 'pcs property describe' for a description of the properties.</dd> 
<dt>unset &lt;property&gt; ...</dt> 
<dd>Remove property from configuration. See 'pcs property describe' for a description of the properties.</dd>
</dl> <h3>constraint</h3>
<dl> 
<dt>[config] [<b>--full</b>] [<b>--all</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List all current constraints that are not expired. If <b>--all</b> is specified also show expired constraints. If <b>--full</b> is specified also list the constraint ids. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>location &lt;resource&gt; prefers &lt;node&gt;[=&lt;score&gt;] [&lt;node&gt;[=&lt;score&gt;]]...</dt> 
<dd>Create a location constraint on a resource to prefer the specified node with score (default score: INFINITY). Resource may be either a resource id &lt;resource_id&gt; or %&lt;resource_id&gt; or resource%&lt;resource_id&gt;, or a resource name regular expression regexp%&lt;resource_pattern&gt;.</dd> 
<dt>location &lt;resource&gt; avoids &lt;node&gt;[=&lt;score&gt;] [&lt;node&gt;[=&lt;score&gt;]]...</dt> 
<dd>Create a location constraint on a resource to avoid the specified node with score (default score: INFINITY). Resource may be either a resource id &lt;resource_id&gt; or %&lt;resource_id&gt; or resource%&lt;resource_id&gt;, or a resource name regular expression regexp%&lt;resource_pattern&gt;.</dd> 
<dt>location &lt;resource&gt; rule [id=&lt;rule id&gt;] [resource-discovery=&lt;option&gt;] [role=Promoted|Unpromoted] [constraint-id=&lt;id&gt;] [score=&lt;score&gt; | score-attribute=&lt;attribute&gt;] &lt;expression&gt;</dt> 
<dd>Creates a location constraint with a rule on the specified resource where expression looks like one of the following: <br/> defined|not_defined &lt;node attribute&gt; <br/> &lt;node attribute&gt; lt|gt|lte|gte|eq|ne [string|integer|number|version] &lt;value&gt; <br/> date gt|lt &lt;date&gt; <br/> date in_range &lt;date&gt; to &lt;date&gt; <br/> date in_range &lt;date&gt; to duration &lt;duration options&gt;... <br/> date-spec &lt;date-spec options&gt;... <br/> &lt;expression&gt; and|or &lt;expression&gt; <br/> ( &lt;expression&gt; ) <br/> Dates are expected to conform to ISO 8601 format. <p>Duration options are: years, months, weeks, days, hours, minutes, seconds. Value for these options is an integer.</p> <p>Date-spec options are: years, weekyears, months, weeks, yeardays, monthdays, weekdays, hours, minutes, seconds. Value for these options is an integer or a range written as integer-integer.</p> <p>Resource may be either a resource id &lt;resource_id&gt; or %&lt;resource_id&gt; or resource%&lt;resource_id&gt;, or a resource name regular expression regexp%&lt;resource_pattern&gt;.</p> <p>If score is omitted it defaults to INFINITY. If id is omitted one is generated from the resource id. If resource-discovery is omitted it defaults to 'always'.</p> </dd> 
<dt>location [config [resources [&lt;resource reference&gt;...]] | [nodes [&lt;node&gt;...]]] [<b>--full</b>] [<b>--all</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List all the current location constraints that are not expired. If 'resources' is specified, location constraints are displayed per resource. If 'nodes' is specified, location constraints are displayed per node. If specific nodes, resources or resource name regular expressions are specified, only constraints containing those will be shown. Resource reference may be either a resource id &lt;resource_id&gt; or %&lt;resource_id&gt; or resource%&lt;resource_id&gt;, or a resource name regular expression regexp%&lt;resource_pattern&gt;. If <b>--full</b> is specified show the internal constraint id's as well. If <b>--all</b> is specified show the expired constraints. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>location add &lt;id&gt; &lt;resource&gt; &lt;node&gt; [score=&lt;score&gt;] [resource-discovery=&lt;option&gt;]</dt> 
<dd>Add a location constraint with the appropriate id for the specified resource, node name and score (default score: INFINITY). Resource may be either a resource id &lt;resource_id&gt; or %&lt;resource_id&gt; or resource%&lt;resource_id&gt;, or a resource name regular expression regexp%&lt;resource_pattern&gt;.</dd> 
<dt>location delete &lt;id&gt;...</dt> 
<dd>Remove location constraints with the specified ids.</dd> 
<dt>location remove &lt;id&gt;...</dt> 
<dd>Remove location constraints with the specified ids.</dd> 
<dt>order [config] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List all current ordering constraints (if <b>--full</b> is specified show the internal constraint id's as well). There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>order [action] &lt;resource id&gt; then [action] &lt;resource id&gt; [options]</dt> 
<dd>Add an ordering constraint specifying actions (start, stop, promote, demote) and if no action is specified the default action will be start. Available options are kind=Optional/Mandatory/Serialize, symmetrical=true/false, require-all=true/false and id=&lt;constraint-id&gt;.</dd> 
<dt>order set &lt;resource1&gt; [resourceN]... [options] [set &lt;resourceX&gt; ... [options]] [setoptions [constraint_options]]</dt> 
<dd>Create an ordered set of resources. Available options are sequential=true/false, require-all=true/false and action=start/promote/demote/stop. Available constraint_options are id=&lt;constraint-id&gt;, kind=Optional/Mandatory/Serialize and symmetrical=true/false.</dd> 
<dt>order delete &lt;resource1&gt; [resourceN]...</dt> 
<dd>Remove resource from any ordering constraint</dd> 
<dt>order remove &lt;resource1&gt; [resourceN]...</dt> 
<dd>Remove resource from any ordering constraint</dd> 
<dt>colocation [config] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List all current colocation constraints (if <b>--full</b> is specified show the internal constraint id's as well). There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>colocation add [&lt;role&gt;] &lt;source resource id&gt; with [&lt;role&gt;] &lt;target resource id&gt; [score=&lt;score&gt;] [&lt;options&gt;] [id=&lt;constraint-id&gt;]</dt> 
<dd>Request &lt;source resource&gt; to run on the same node where pacemaker has determined &lt;target resource&gt; should run. Positive values of score mean the resources should be run on the same node, negative values mean the resources should not be run on the same node. Specifying 'INFINITY' (or '-INFINITY') for the score forces &lt;source resource&gt; to run (or not run) with &lt;target resource&gt; (score defaults to &quot;INFINITY&quot;). A role can be: 'Promoted', 'Unpromoted', 'Started', 'Stopped' (if no role is specified, it defaults to 'Started').</dd> 
<dt>colocation set &lt;resource1&gt; [resourceN]... [options] [set &lt;resourceX&gt; ... [options]] [setoptions [constraint_options]]</dt> 
<dd>Create a colocation constraint with a resource set. Available options are sequential=true/false and role=Stopped/Started/Promoted/Unpromoted. Available constraint_options are id and score.</dd> 
<dt>colocation delete &lt;source resource id&gt; &lt;target resource id&gt;</dt> 
<dd>Remove colocation constraints with specified resources.</dd> 
<dt>colocation remove &lt;source resource id&gt; &lt;target resource id&gt;</dt> 
<dd>Remove colocation constraints with specified resources.</dd> 
<dt>ticket [config] [<b>--full</b>] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>List all current ticket constraints (if <b>--full</b> is specified show the internal constraint id's as well). There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>ticket add &lt;ticket&gt; [&lt;role&gt;] &lt;resource id&gt; [&lt;options&gt;] [id=&lt;constraint-id&gt;]</dt> 
<dd>Create a ticket constraint for &lt;resource id&gt;. Available option is loss-policy=fence/stop/freeze/demote. A role can be Promoted, Unpromoted, Started or Stopped.</dd> 
<dt>ticket set &lt;resource1&gt; [&lt;resourceN&gt;]... [&lt;options&gt;] [set &lt;resourceX&gt; ... [&lt;options&gt;]] setoptions &lt;constraint_options&gt;</dt> 
<dd>Create a ticket constraint with a resource set. Available options are role=Stopped/Started/Promoted/Unpromoted. Required constraint option is ticket=&lt;ticket&gt;. Optional constraint options are id=&lt;constraint-id&gt; and loss-policy=fence/stop/freeze/demote.</dd> 
<dt>ticket delete &lt;ticket&gt; &lt;resource id&gt;</dt> 
<dd>Remove all ticket constraints with &lt;ticket&gt; from &lt;resource id&gt;.</dd> 
<dt>ticket remove &lt;ticket&gt; &lt;resource id&gt;</dt> 
<dd>Remove all ticket constraints with &lt;ticket&gt; from &lt;resource id&gt;.</dd> 
<dt>delete &lt;constraint id&gt;...</dt> 
<dd>Remove constraint(s) or constraint rules with the specified id(s).</dd> 
<dt>remove &lt;constraint id&gt;...</dt> 
<dd>Remove constraint(s) or constraint rules with the specified id(s).</dd> 
<dt>ref &lt;resource&gt;...</dt> 
<dd>List constraints referencing specified resource.</dd>
</dl> <h3>qdevice</h3>
<dl> 
<dt>status &lt;device model&gt; [<b>--full</b>] [&lt;cluster name&gt;]</dt> 
<dd>Show runtime status of specified model of quorum device provider. Using <b>--full</b> will give more detailed output. If &lt;cluster name&gt; is specified, only information about the specified cluster will be displayed.</dd> 
<dt>setup model &lt;device model&gt; [<b>--enable</b>] [<b>--start</b>]</dt> 
<dd>Configure specified model of quorum device provider. Quorum device then can be added to clusters by running &quot;pcs quorum device add&quot; command in a cluster. <b>--start</b> will also start the provider. <b>--enable</b> will configure the provider to start on boot.</dd> 
<dt>destroy &lt;device model&gt;</dt> 
<dd>Disable and stop specified model of quorum device provider and delete its configuration files.</dd> 
<dt>start &lt;device model&gt;</dt> 
<dd>Start specified model of quorum device provider.</dd> 
<dt>stop &lt;device model&gt;</dt> 
<dd>Stop specified model of quorum device provider.</dd> 
<dt>kill &lt;device model&gt;</dt> 
<dd>Force specified model of quorum device provider to stop (performs kill -9). Note that init system (e.g. systemd) can detect that the qdevice is not running and start it again. If you want to stop the qdevice, run &quot;pcs qdevice stop&quot; command.</dd> 
<dt>enable &lt;device model&gt;</dt> 
<dd>Configure specified model of quorum device provider to start on boot.</dd> 
<dt>disable &lt;device model&gt;</dt> 
<dd>Configure specified model of quorum device provider to not start on boot.</dd>
</dl> <h3>quorum</h3>
<dl> 
<dt>[config]</dt> 
<dd>Show quorum configuration.</dd> 
<dt>status</dt> 
<dd>Show quorum runtime status.</dd> 
<dt>device add [&lt;generic options&gt;] model &lt;device model&gt; [&lt;model options&gt;] [heuristics &lt;heuristics options&gt;]</dt> 
<dd>Add a quorum device to the cluster. Quorum device should be configured first with &quot;pcs qdevice setup&quot;. It is not possible to use more than one quorum device in a cluster simultaneously. <br/> Currently the only supported model is 'net'. It requires model options 'algorithm' and 'host' to be specified. Options are documented in <a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a>(8) man page; generic options are 'sync_timeout' and 'timeout', for model net options check the quorum.device.net section, for heuristics options see the quorum.device.heuristics section. Pcs automatically creates and distributes TLS certificates and sets the 'tls' model option to the default value 'on'. <br/> Example: pcs quorum device add model net algorithm=lms host=qnetd.internal.example.com</dd> 
<dt>device heuristics delete</dt> 
<dd>Remove all heuristics settings of the configured quorum device.</dd> 
<dt>device heuristics remove</dt> 
<dd>Remove all heuristics settings of the configured quorum device.</dd> 
<dt>device delete</dt> 
<dd>Remove a quorum device from the cluster.</dd> 
<dt>device remove</dt> 
<dd>Remove a quorum device from the cluster.</dd> 
<dt>device status [<b>--full</b>]</dt> 
<dd>Show quorum device runtime status. Using <b>--full</b> will give more detailed output.</dd> 
<dt>device update [&lt;generic options&gt;] [model &lt;model options&gt;] [heuristics &lt;heuristics options&gt;]</dt> 
<dd>Add, remove or change quorum device options. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. Requires the cluster to be stopped. Model and options are all documented in <a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a>(8) man page; for heuristics options check the quorum.device.heuristics subkey section, for model options check the quorum.device.&lt;device model&gt; subkey sections. <p>WARNING: If you want to change &quot;host&quot; option of qdevice model net, use &quot;pcs quorum device remove&quot; and &quot;pcs quorum device add&quot; commands to set up configuration properly unless old and new host is the same machine.</p> </dd> 
<dt>expected-votes &lt;votes&gt;</dt> 
<dd>Set expected votes in the live cluster to specified value. This only affects the live cluster, not changes any configuration files.</dd> 
<dt>unblock [<b>--yes</b>]</dt> 
<dd>Cancel waiting for all nodes when establishing quorum. Useful in situations where you know the cluster is inquorate, but you are confident that the cluster should proceed with resource management regardless. This command should ONLY be used when nodes which the cluster is waiting for have been confirmed to be powered off and to have no access to shared resources. <p><b>WARNING: If the nodes are not actually powered off or they do have access to shared resources, data corruption/cluster failure can occur. To prevent accidental running of this command, <b>--yes</b> or interactive user response is required in order to proceed.</b></p> </dd> 
<dt>update [auto_tie_breaker=[0|1]] [last_man_standing=[0|1]] [last_man_standing_window=[&lt;time in ms&gt;]] [wait_for_all=[0|1]]</dt> 
<dd>Add, remove or change quorum options. At least one option must be specified. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='. Options are documented in corosync's <a href="/docs/linux/man/5-votequorum/">votequorum</a>(5) man page. Requires the cluster to be stopped.</dd>
</dl> <h3>booth</h3>
<dl> 
<dt>setup sites &lt;address&gt; &lt;address&gt; [&lt;address&gt;...] [arbitrators &lt;address&gt; ...] [<b>--force</b>]</dt> 
<dd>Write new booth configuration with specified sites and arbitrators. Total number of peers (sites and arbitrators) must be odd. When the configuration file already exists, command fails unless <b>--force</b> is specified.</dd> 
<dt>destroy</dt> 
<dd>Remove booth configuration files.</dd> 
<dt>ticket add &lt;ticket&gt; [&lt;name&gt;=&lt;value&gt; ...]</dt> 
<dd>Add new ticket to the local site configuration. Ticket options are specified in booth manpage.</dd> 
<dt>ticket delete &lt;ticket&gt;</dt> 
<dd>Remove the specified ticket from the local site configuration. The ticket remains loaded in the current CIB and should be cleaned up using the &quot;pcs ticket cleanup&quot; command.</dd> 
<dt>ticket remove &lt;ticket&gt;</dt> 
<dd>Remove the specified ticket from the local site configuration. The ticket remains loaded in the current CIB and should be cleaned up using the &quot;pcs ticket cleanup&quot; command.</dd> 
<dt>ticket cleanup [ticket]</dt> 
<dd>Remove tickets from CIB at the local site. If no ticket name is provided, remove all the tickets present in the CIB but not in the booth configuration. If the ticket name is specified, then remove the specified ticket from CIB.</dd> 
<dt>ticket standby &lt;ticket&gt;</dt> 
<dd>Tell the cluster on the local site that this ticket is standby. The dependent resources will be stopped or demoted gracefully without triggering loss-policies.</dd> 
<dt>ticket unstandby &lt;ticket&gt;</dt> 
<dd>Tell the cluster on the local site that this ticket is no longer standby.</dd> 
<dt>config [&lt;node&gt;]</dt> 
<dd>Show booth configuration from the specified node or from the current node if node not specified.</dd> 
<dt>create ip &lt;address&gt;</dt> 
<dd>Make the cluster run booth service on the specified ip address as a cluster resource. Typically this is used to run booth site.</dd> 
<dt>delete [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Remove booth resources created by the &quot;pcs booth create&quot; command. <p>If <b>--no-stop</b> is specified, the resources will not be stopped before their deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>remove [<b>--no-stop</b>] [<b>--future</b>]</dt> 
<dd>Remove booth resources created by the &quot;pcs booth create&quot; command. <p>If <b>--no-stop</b> is specified, the resources will not be stopped before their deletion. This may result in orphaned resources being left behind in case the deleted resources are not already stopped.</p> <p>Using <b>--force</b> currently also means the resources will not be stopped before their deletion. If you need to use <b>--force</b> and still want to stop the resources, you need to combine it with the <b>--future</b> flag.</p> </dd> 
<dt>restart</dt> 
<dd>Restart booth resources created by the &quot;pcs booth create&quot; command.</dd> 
<dt>ticket grant &lt;ticket&gt; [&lt;site address&gt;]</dt> 
<dd>Grant the ticket to the site specified by the address, hence to the booth formation this site is a member of. When this specification is omitted, site address that has been specified with 'pcs booth create' command is used. Specifying site address is therefore mandatory when running this command at a host in an arbitrator role. <br/> Note that the ticket must not be already granted in given booth formation; for an ad-hoc (and, in the worst case, abrupt, for a lack of a direct atomicity) change of this preference baring direct interventions at the sites, the ticket needs to be revoked first, only then it can be granted at another site again.</dd> 
<dt>ticket revoke &lt;ticket&gt; [&lt;site address&gt;]</dt> 
<dd>Revoke the ticket in the booth formation as identified with one of its member sites specified by the address. When this specification is omitted, site address that has been specified with a prior 'pcs booth create' command is used. Specifying site address is therefore mandatory when running this command at a host in an arbitrator role.</dd> 
<dt>status</dt> 
<dd>Print current status of booth on the local node.</dd> 
<dt>pull &lt;node&gt;</dt> 
<dd>Pull booth configuration from the specified node. Pull booth configuration from the specified node. After pulling the configuration, the booth should be restarted. In case any tickets were removed, the &quot;pcs ticket cleanup&quot; command should be used to remove any leftover tickets still loaded in the CIB at the current site.</dd> 
<dt>sync [<b>--skip-offline</b>]</dt> 
<dd>Send booth configuration from the local node to all nodes in the cluster.</dd> 
<dt>enable</dt> 
<dd>Enable booth arbitrator service.</dd> 
<dt>disable</dt> 
<dd>Disable booth arbitrator service.</dd> 
<dt>start</dt> 
<dd>Start booth arbitrator service.</dd> 
<dt>stop</dt> 
<dd>Stop booth arbitrator service.</dd>
</dl> <h3>status</h3>
<dl> 
<dt>[status] [<b>--full</b>] [<b>--hide-inactive</b>]</dt> 
<dd>View all information about the cluster and resources (<b>--full</b> provides more details, <b>--hide-inactive</b> hides inactive resources).</dd> 
<dt>resources [&lt;resource id | tag id&gt;] [node=&lt;node&gt;] [<b>--hide-inactive</b>]</dt> 
<dd>Show status of all currently configured resources. If <b>--hide-inactive</b> is specified, only show active resources. If a resource or tag id is specified, only show status of the specified resource or resources in the specified tag. If node is specified, only show status of resources configured for the specified node.</dd> 
<dt>cluster</dt> 
<dd>View current cluster status.</dd> 
<dt>corosync</dt> 
<dd>View current membership information as seen by corosync.</dd> 
<dt>quorum</dt> 
<dd>View current quorum status.</dd> 
<dt>qdevice &lt;device model&gt; [<b>--full</b>] [&lt;cluster name&gt;]</dt> 
<dd>Show runtime status of specified model of quorum device provider. Using <b>--full</b> will give more detailed output. If &lt;cluster name&gt; is specified, only information about the specified cluster will be displayed.</dd> 
<dt>booth</dt> 
<dd>Print current status of booth on the local node.</dd> 
<dt>nodes [corosync | both | config]</dt> 
<dd>View current status of nodes from pacemaker. If 'corosync' is specified, view current status of nodes from corosync instead. If 'both' is specified, view current status of nodes from both corosync &amp; pacemaker. If 'config' is specified, print nodes from corosync &amp; pacemaker configuration.</dd> 
<dt>pcsd [&lt;node&gt;]...</dt> 
<dd>Show current status of pcsd on nodes specified, or on all nodes configured in the local cluster if no nodes are specified.</dd> 
<dt>xml</dt> 
<dd>View xml version of status (output from crm_mon <b>-r</b> <b>-1</b> <b>-X</b>).</dd> 
<dt>wait [&lt;timeout&gt;]</dt> 
<dd>Wait for the cluster to settle into stable state. Timeout can be specified as bare number which describes number of seconds or number with unit (s or sec for seconds, m or min for minutes, h or hr for hours). If 'timeout' is not specified or set to zero, it defaults to 60 minutes. <br/> Example: pcs status wait 30min</dd> 
<dt>query resource &lt;resource-id&gt; exists [<b>--quiet</b>]</dt> 
<dd>Query the existence of the resource. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; is-stonith [<b>--quiet</b>]</dt> 
<dd>Query if the resource is a stonith resource. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; is-type (primitive | group | clone [unique] [promotable] | bundle [unique]) [<b>--quiet</b>]</dt> 
<dd>Query if the resource is of given type. Allows to query whether clones are globally unique or promotable. Allows to query whether bundles are globally unique. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; get-type</dt> 
<dd>Get type of a resource in pacemaker cluster. The output is one of 'primitive', 'group', 'clone', 'clone unique', 'clone promotable', 'clone unique promotable', 'bundle' or 'bundle unique'.</dd> 
<dt>query resource &lt;resource-id&gt; is-state &lt;state&gt; [on-node &lt;node-name&gt;] [members all|any|none] [instances all|any|none] [<b>--quiet</b>]</dt> 
<dd>Query if the resource is in the given state. &lt;state&gt; can be one of 'active', 'blocked', 'demoting', 'disabled', 'enabled', 'failed', 'failure_ignored', 'locked_to', 'maintenance', 'managed', 'migrating', 'monitoring', 'orphaned', 'pending', 'promoted', 'promoting', 'started', 'starting', 'stopped', 'stopping', 'unmanaged' or 'unpromoted'. <p>States 'starting', 'stopping', 'promoting', 'demoting', 'migrating' and 'monitoring' describe that resource operation (start, stop, promote, demote, migrate_from/to, or monitor) is currently in progress on the resource. 'pending' will evaluate to true if any of these operations is currently in progress on the resource.</p> <p>State 'locked_to' allows to specify node name of the node that the resource is locked to.</p> <p>With groups, the state is read and evaluated on the group first. If the state cannot be determined from only the group, evaluate the state of the member resources and return true if the query is true for ALL of the members. 'members' can be used to specify how to evaluate the states of the members. If 'members' is specified, then always evaluate the query only on the member resources without looking at the group itself. This means that for example queries for 'started' and 'stopped' on a group with one started and one stopped member will both evaluate as false at the same time if 'members' is not specified or it is set to 'all'.</p> <p>With clones and bundles, the state is read and evaluated on the clone or bundle first. If the state cannot be determined from only the clone or bundle, evaluate the state on the instances and return true if the query is true for ANY of the instances. 'instances' can be used to specify how to evaluate the state of the instances. If 'instances' is specified, then always evaluate the query only on the instances without looking at the clone or bundle themselves. This means that for example queries for 'started' and 'stopped' on a clone with one started and one stopped instance will both evaluate as true at the same time if 'instances' is not specified or it is set to 'any'.</p> <p>'on-node' can be used to test whether the resource is in given state on the node with the given name. If 'on-node' is used, then always check only the member resources for groups and instances for clones or bundles.</p> <p>Queries on the state of cloned or bundled resources are evaluated similarly to queries on clones or bundles. Evaluate the state of every instance and return true if the query is true for ANY of the instances. 'instances' can be used to specify how the query should be evaluated. It is possible to query single specific instance of unique clones or bundles by using resource id together with the suffix that distinguishes instances for unique clones and bundles. <br/> Example: Query if any instance of resource is started <br/> pcs status query resource resource_id is-state started <br/> Example: Query if one specific instance is started <br/> pcs status query resource resource_id:0 is-state started</p> <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; is-in-group [&lt;group-id&gt;] [<b>--quiet</b>]</dt> 
<dd>Query if the resource is in any group or in a group with the specified id. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> Print the id of the group on new line if the resource is in any group. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; is-in-clone [&lt;clone-id&gt;] [<b>--quiet</b>]</dt> 
<dd>Query if the resource is in any clone or in a clone with the specified id. Resource that is in a cloned group is considered to be in the clone itself. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> Print the id of the clone on new line if the resource is in any clone. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; is-in-bundle [&lt;bundle-id&gt;] [<b>--quiet</b>]</dt> 
<dd>Query if the resource is in any bundle or in a bundle with the specified id. <p>Print 'True' and exit with 0 if the query evaluates to true. Exit with 1 if an error occurs while performing the query. Print 'False' and exit with 2 otherwise. <br/> Print the id of the bundle on new line if the resource is in any bundle. <br/> If <b>--quiet</b> is specified, do not print any output and just exit with the appropriate return code.</p> </dd> 
<dt>query resource &lt;resource-id&gt; get-nodes</dt> 
<dd>Get all nodes on which the resource is running. With groups, return nodes on which any of the members is running. For clones or bundles, return nodes on which any of the instances or replicas are running. <p>Print each node name on new line.</p> </dd> 
<dt>query resource &lt;resource-id&gt; get-members</dt> 
<dd>Get ids of member resources of the resource. Only useful for group, clone and bundle resources. <p>Print each member id on new line.</p> </dd> 
<dt>query resource &lt;resource-id&gt; get-index-in-group</dt> 
<dd>Get an index of the resource in a group. The first resource in a group has an index of 0. Usable only for resources that are in a group.</dd>
</dl> <h3>config</h3>
<dl> 
<dt>[show]</dt> 
<dd>View full cluster configuration.</dd> 
<dt>backup [filename]</dt> 
<dd>Creates the tarball containing the cluster configuration files. If filename is not specified the standard output will be used.</dd> 
<dt>restore [<b>--local</b>] [filename]</dt> 
<dd>Restores the cluster configuration files on all nodes from the backup. If filename is not specified the standard input will be used. If <b>--local</b> is specified only the files on the current node will be restored.</dd> 
<dt>checkpoint</dt> 
<dd>List all available configuration checkpoints.</dd> 
<dt>checkpoint view &lt;checkpoint_number&gt;</dt> 
<dd>Show specified configuration checkpoint.</dd> 
<dt>checkpoint diff &lt;checkpoint_number&gt; &lt;checkpoint_number&gt;</dt> 
<dd>Show differences between the two specified checkpoints. Use checkpoint number 'live' to compare a checkpoint to the current live configuration.</dd> 
<dt>checkpoint restore &lt;checkpoint_number&gt;</dt> 
<dd>Restore cluster configuration to specified checkpoint.</dd>
</dl> <h3>pcsd</h3>
<dl> 
<dt>certkey &lt;certificate file&gt; &lt;key file&gt;</dt> 
<dd>Load custom certificate and key files for use in pcsd.</dd> 
<dt>status [&lt;node&gt;]...</dt> 
<dd>Show current status of pcsd on nodes specified, or on all nodes configured in the local cluster if no nodes are specified.</dd> 
<dt>sync-certificates</dt> 
<dd>Sync pcsd certificates to all nodes in the local cluster.</dd> 
<dt>deauth [&lt;token&gt;]...</dt> 
<dd>Delete locally stored authentication tokens used by remote systems to connect to the local pcsd instance. If no tokens are specified all tokens will be deleted. After this command is run other nodes will need to re-authenticate against this node to be able to connect to it.</dd>
</dl> <h3>host</h3>
<dl> 
<dt>auth (&lt;host name&gt; [addr=&lt;address&gt;[:&lt;port&gt;]])... [<b>-u</b> &lt;username&gt;] [<b>-p</b> &lt;password&gt;]</dt> 
<dd>Authenticate local pcs/pcsd against pcsd on specified hosts. It is possible to specify an address and a port via which pcs/pcsd will communicate with each host. If an address is not specified a host name will be used. If a port is not specified 2224 will be used.</dd> 
<dt>deauth [&lt;host name&gt;]...</dt> 
<dd>Delete authentication tokens which allow pcs/pcsd on the current system to connect to remote pcsd instances on specified host names. If the current system is a member of a cluster, the tokens will be deleted from all nodes in the cluster. If no host names are specified all tokens will be deleted. After this command is run this node will need to re-authenticate against other nodes to be able to connect to them.</dd>
</dl> <h3>node</h3>
<dl> 
<dt>attribute [[&lt;node&gt;] [<b>--name</b> &lt;name&gt;] | (<b>--output-format</b> text|cmd|json) | &lt;node&gt; &lt;name&gt;=&lt;value&gt; ...]</dt> 
<dd>Manage node attributes. If no parameters are specified, show attributes of all nodes. If one parameter is specified, show attributes of specified node. If <b>--name</b> is specified, show specified attribute's value from all nodes. If more parameters are specified, set attributes of specified node. Attributes can be removed by setting an attribute without a value. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.  </dd> 
<dt>maintenance [<b>--all</b> | &lt;node&gt;...] [<b>--wait</b>[=n]]</dt> 
<dd>Put specified node(s) into maintenance mode, if no nodes or options are specified the current node will be put into maintenance mode, if <b>--all</b> is specified all nodes will be put into maintenance mode. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the node(s) to be put into maintenance mode and then return 0 on success or 1 if the operation not succeeded yet. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>unmaintenance [<b>--all</b> | &lt;node&gt;...] [<b>--wait</b>[=n]]</dt> 
<dd>Remove node(s) from maintenance mode, if no nodes or options are specified the current node will be removed from maintenance mode, if <b>--all</b> is specified all nodes will be removed from maintenance mode. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the node(s) to be removed from maintenance mode and then return 0 on success or 1 if the operation not succeeded yet. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>standby [<b>--all</b> | &lt;node&gt;...] [<b>--wait</b>[=n]]</dt> 
<dd>Put specified node(s) into standby mode (the node specified will no longer be able to host resources), if no nodes or options are specified the current node will be put into standby mode, if <b>--all</b> is specified all nodes will be put into standby mode. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the node(s) to be put into standby mode and then return 0 on success or 1 if the operation not succeeded yet. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>unstandby [<b>--all</b> | &lt;node&gt;...] [<b>--wait</b>[=n]]</dt> 
<dd>Remove node(s) from standby mode (the node specified will now be able to host resources), if no nodes or options are specified the current node will be removed from standby mode, if <b>--all</b> is specified all nodes will be removed from standby mode. If <b>--wait</b> is specified, pcs will wait up to 'n' seconds for the node(s) to be removed from standby mode and then return 0 on success or 1 if the operation not succeeded yet. If 'n' is not specified it defaults to 60 minutes.</dd> 
<dt>utilization [[&lt;node&gt;] [<b>--name</b> &lt;name&gt;] | (<b>--output-format</b> text|cmd|json) | &lt;node&gt; &lt;name&gt;=&lt;value&gt; ...]</dt> 
<dd>Add specified utilization options to specified node. If node is not specified, shows utilization of all nodes. If <b>--name</b> is specified, shows specified utilization value from all nodes. If utilization options are not specified, shows utilization of specified node. Utilization option should be in format name=value, value has to be integer. Options may be removed by setting an option without a value. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration. <p>Example: pcs node utilization node1 cpu=4 ram= For the utilization configuration to be in effect, cluster property 'placement-strategy' must be configured accordingly.</p> </dd>
</dl> <h3>alert</h3>
<dl> 
<dt>[config] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>Show all configured alerts. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>create path=&lt;path&gt; [id=&lt;alert-id&gt;] [description=&lt;description&gt;] [options [&lt;option&gt;=&lt;value&gt;]...] [meta [&lt;meta-option&gt;=&lt;value&gt;]...]</dt> 
<dd>Define an alert handler with specified path. Id will be automatically generated if it is not specified.</dd> 
<dt>update &lt;alert-id&gt; [path=&lt;path&gt;] [description=&lt;description&gt;] [options [&lt;option&gt;=&lt;value&gt;]...] [meta [&lt;meta-option&gt;=&lt;value&gt;]...]</dt> 
<dd>Update an existing alert handler with specified id. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</dd> 
<dt>delete &lt;alert-id&gt; ...</dt> 
<dd>Remove alert handlers with specified ids.</dd> 
<dt>remove &lt;alert-id&gt; ...</dt> 
<dd>Remove alert handlers with specified ids.</dd> 
<dt>recipient add &lt;alert-id&gt; value=&lt;recipient-value&gt; [id=&lt;recipient-id&gt;] [description=&lt;description&gt;] [options [&lt;option&gt;=&lt;value&gt;]...] [meta [&lt;meta-option&gt;=&lt;value&gt;]...]</dt> 
<dd>Add new recipient to specified alert handler.</dd> 
<dt>recipient update &lt;recipient-id&gt; [value=&lt;recipient-value&gt;] [description=&lt;description&gt;] [options [&lt;option&gt;=&lt;value&gt;]...] [meta [&lt;meta-option&gt;=&lt;value&gt;]...]</dt> 
<dd>Update an existing recipient identified by its id. Unspecified options will be kept unchanged. If you wish to remove an option, set it to empty value, i.e. 'option_name='.</dd> 
<dt>recipient delete &lt;recipient-id&gt; ...</dt> 
<dd>Remove specified recipients.</dd> 
<dt>recipient remove &lt;recipient-id&gt; ...</dt> 
<dd>Remove specified recipients.</dd>
</dl> <h3>client</h3>
<dl> 
<dt>local-auth [&lt;pcsd-port&gt;] [-u &lt;username&gt;] [-p &lt;password&gt;]</dt> 
<dd>Authenticate current user to local pcsd. This is required to run some pcs commands which may require permissions of root user such as 'pcs cluster start'.</dd>
</dl> <h3>dr</h3>
<dl> 
<dt>config</dt> 
<dd>Display disaster-recovery configuration from the local node.</dd> 
<dt>status [<b>--full</b>] [<b>--hide-inactive</b>]</dt> 
<dd>Display status of the local and the remote site cluster (<b>--full</b> provides more details, <b>--hide-inactive</b> hides inactive resources).</dd> 
<dt>set-recovery-site &lt;recovery site node&gt;</dt> 
<dd>Set up disaster-recovery with the local cluster being the primary site. The recovery site is defined by a name of one of its nodes.</dd> 
<dt>destroy</dt> 
<dd>Permanently destroy disaster-recovery configuration on all sites.</dd>
</dl> <h3>tag</h3>
<dl> 
<dt>[config [&lt;tag id&gt;...]] [<b>--output-format</b> text|cmd|json]</dt> 
<dd>Display configured tags. There are 3 formats of output available: 'cmd', 'json' and 'text', default is 'text'. Format 'text' is a human friendly output. Format 'cmd' prints pcs commands which can be used to recreate the same configuration. Format 'json' is a machine oriented output of the configuration.</dd> 
<dt>create &lt;tag id&gt; &lt;id&gt; [&lt;id&gt;]...</dt> 
<dd>Create a tag containing the specified ids.</dd> 
<dt>delete &lt;tag id&gt;...</dt> 
<dd>Delete specified tags.</dd> 
<dt>remove &lt;tag id&gt;...</dt> 
<dd>Delete specified tags.</dd> 
<dt>update &lt;tag id&gt; [add &lt;id&gt; [&lt;id&gt;]... [<b>--before</b> &lt;id&gt; | <b>--after</b> &lt;id&gt;]] [remove &lt;id&gt; [&lt;id&gt;]...]</dt> 
<dd>Update a tag using the specified ids. Ids can be added, removed or moved in a tag. You can use <b>--before</b> or <b>--after</b> to specify the position of the added ids relatively to some id already existing in the tag. By adding ids to a tag they are already in and specifying <b>--after</b> or <b>--before</b> you can move the ids in the tag.</dd>
</dl> <h3>cib</h3>
<dl> 
<dt>element description &lt;element-id&gt;</dt> 
<dd>Get the description of a CIB element.</dd> 
<dt>element description &lt;element-id&gt; &lt;description text&gt;</dt> 
<dd>Set a description to a CIB element. If you wish to remove a description, set it to an empty string.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show all resources</dt> 
<dd><b># pcs resource config</b></dd> 
<dt>Show options specific to the 'VirtualIP' resource</dt> 
<dd><b># pcs resource config VirtualIP</b></dd> 
<dt>Create a new resource called 'VirtualIP' with options</dt> 
<dd><b># pcs resource create VirtualIP ocf:heartbeat:IPaddr2 ip=192.168.0.99 cidr_netmask=32 nic=eth2 op monitor interval=30s</b></dd> 
<dt>Create a new resource called 'VirtualIP' with options</dt> 
<dd><b># pcs resource create VirtualIP IPaddr2 ip=192.168.0.99 cidr_netmask=32 nic=eth2 op monitor interval=30s</b></dd> 
<dt>Change the ip address of VirtualIP and remove the nic option</dt> 
<dd><b># pcs resource update VirtualIP ip=192.168.0.98 nic=</b></dd> 
<dt>Delete the VirtualIP resource</dt> 
<dd><b># pcs resource delete VirtualIP</b></dd> 
<dt>Create the MyStonith stonith fence_virt device which can fence host 'f1'</dt> 
<dd><b># pcs stonith create MyStonith fence_virt pcmk_host_list=f1</b></dd> 
<dt>Set the stonith-enabled property to false on the cluster (which disables stonith)</dt> 
<dd><b># pcs property set stonith-enabled=false</b></dd>
</dl> <h2>USING --FORCE IN PCS COMMANDS</h2>
<p>Various pcs commands accept the <b>--force</b> option. Its purpose is to override some of checks that pcs is doing or some of errors that may occur when a pcs command is run. When such error occurs, pcs will print the error with a note it may be overridden. The exact behavior of the option is different for each pcs command. Using the <b>--force</b> option can lead into situations that would normally be prevented by logic of pcs commands and therefore <b>its use is strongly discouraged unless you know what you are doing</b>.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>EDITOR</dt> 
<dd>Path to a plain-text editor. This is used when pcs is requested to present a text for the user to edit.</dd> 
<dt>no_proxy, https_proxy, all_proxy, NO_PROXY, HTTPS_PROXY, ALL_PROXY</dt> 
<dd>These environment variables (listed according to their priorities) control how pcs handles proxy servers when connecting to cluster nodes. See <a href="/docs/linux/man/1-curl/">curl</a>(1) man page for details.</dd>
</dl> <h2>CHANGES IN PCS-0.12</h2>
<p>This section summarizes the most important changes in commands done in pcs-0.12.x compared to pcs-0.11.x. For detailed description of current commands see above.</p> <h3>Pacemaker 3 changes</h3>
<dl> 
<dt>Following pacemaker 3, pcs has dropped support for:</dt> 
<dd>nagios and upstart resource classes <br/> rkt containers in bundle resources <br/> multiple rules in a single location constraint</dd>
</dl> <h3>Legacy role names</h3>
<dl> 
<dt>Legacy role names and derived options and keywords are no longer accepted, use 'Promoted', 'Unpromoted', <b>--promoted</b>, 'promotable', 'promoted-max'.</dt> 

</dl> <h3>Mixing resources and stonith resources</h3><p> Using stonith resources in 'pcs resource' commands and resources in 'pcs stonith' commands is no longer allowed.</p> <h3>Resources validation</h3>
<p>When creating or updating a resource or stonith, its options are now validated by the resource or stonith agent. Unless <b>--agent-validation</b> is specified, this does not prevent misconfiguring the resource or stonith by exiting with an error. In pcs-0.11, the validation was done only when <b>--agent-validation</b> was specified.</p> <h3>Pacemaker rules</h3>
<p>Several date-spec and duration options have been removed in pacemaker 3. Therefore, pcs no longer supports them either. Previously supported date-spec and duration options were: hours, monthdays, weekdays, yearsdays, months, weeks, years, weekyears, moon. New date-spec options are: seconds, minutes, hours, monthdays, weekdays, yeardays, months, weeks, years, weekyears. New duration options are: seconds, minutes, hours, days, weeks, months, years. <br/> Using spaces in dates in location constraint rules is no longer allowed. <br/> Rules are supposed to be specified as a single string argument. Specifying rules as multiple arguments has been deprecated and might be removed in a future release.</p> <h3>--yes instead of --force as an alternative to interactive confirmation</h3>
<p>Some pcs commands require interactive confirmation to proceed. Previously, this could be overridden by specifying <b>--force</b>. Since pcs-0.12, using <b>--force</b> for this purpose is deprecated in favor of <b>--yes</b>. The <b>--force</b> flag is kept to override validation errors, which was its originally intended use. Affected commands are: 'pcs cluster destroy', 'pcs quorum unblock', 'pcs stonith confirm', 'pcs stonith sbd device setup' and 'pcs stonith sbd watchdog test'.</p> <h3>acl</h3>
<dl> 
<dt>role assign | unassign</dt> 
<dd>The possibility of not specifying 'user' or 'group' keyword is now deprecated and might be removed in a future release.</dd> 
<dt>show</dt> 
<dd>This deprecated command has been removed. Use 'pcs acl config' instead</dd>
</dl> <h3>alert</h3>
<dl> 
<dt>show</dt> 
<dd>This deprecated command has been removed. Use 'pcs alert config' instead.</dd>
</dl> <h3>cluster</h3>
<dl> 
<dt>certkey</dt> 
<dd>This deprecated command has been removed. Use 'pcs pcsd certkey' instead.</dd> 
<dt>node add-remote | add-guest</dt> 
<dd><b>--wait</b> option is deprecated. Instead, use the 'pcs status wait' command to wait for the cluster to settle into stable state. Use the 'pcs status query resource' commands to verify that the resource is in the expected state after the wait.</dd> 
<dt>node remove-remote | delete-remote</dt> 
<dd>These commands no longer remove location constraints referencing the node name of the removed remote node.</dd> 
<dt>pcsd-status</dt> 
<dd>This deprecated command has been removed. Use 'pcs status pcsd' or 'pcs pcsd status' instead.</dd>
</dl> <h3>constraint</h3>
<dl> 
<dt>colocation add</dt> 
<dd>Specifying score as a standalone value is deprecated in favor of score=value. This makes the command consistent with other commands for creating constraints.</dd> 
<dt>list</dt> 
<dd>This deprecated command, as well as its variants 'pcs constraint [location | colocation | order | ticket] list', has been removed. Use 'pcs constraint [location | colocation | order | ticket] config' instead.</dd> 
<dt>location add</dt> 
<dd>Specifying score as a standalone value is deprecated in favor of score=value. This makes the command consistent with other commands for creating constraints.</dd> 
<dt>rule add | delete | remove</dt> 
<dd>These deprecated commands have been removed, as pacemaker 3 no longer allows location constraints to contain more than one rule.</dd> 
<dt>show</dt> 
<dd>This deprecated command, as well as its variants 'pcs constraint [location | colocation | order | ticket] show', has been removed. Use 'pcs constraint [location | colocation | order | ticket] config' instead.</dd>
</dl> <h3>property</h3>
<dl> 
<dt>list</dt> 
<dd>This deprecated command has been removed. Use 'pcs property config' instead.</dd> 
<dt>show</dt> 
<dd>This deprecated command has been removed. Use 'pcs property config' instead.</dd>
</dl> <h3>resource</h3>
<dl> 
<dt><b>--wait</b> option</dt> 
<dd>This option is deprecated in all resource commands except 'pcs resource restart' and 'pcs resource move'. Instead, use the 'pcs status wait' command to wait for the cluster to settle into stable state. Use the 'pcs status query resource' commands to verify that the resource is in the expected state after the wait.</dd> 
<dt>defaults &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This deprecated command has been removed. Use 'pcs resource defaults update &lt;name&gt;=&lt;value&gt;...' if you only manage one set of defaults, or 'pcs resource defaults set' if you manage several sets of defaults.</dd> 
<dt>move</dt> 
<dd>Since pcs-0.11, this command automatically deletes location constraints used for moving a resource. Therefore, its deprecated flag <b>--autodelete</b> has been removed.</dd> 
<dt>op defaults &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This deprecated command has been removed. Use 'pcs resource op defaults update &lt;name&gt;=&lt;value&gt;...' if you only manage one set of defaults, or 'pcs resource op defaults set' if you manage several sets of defaults.</dd> 
<dt>remove | delete</dt> 
<dd>Removing resources representing remote and guest nodes is no longer possible. Use 'pcs cluster node remove-remote' to remove remote nodes and 'pcs cluster node remove-guest' to remove guest nodes.</dd>
</dl> <h3>stonith</h3>
<dl> 
<dt>create <b>--group</b></dt> 
<dd>Creating stonith resources in groups is no longer allowed.</dd> 
<dt>defaults &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This deprecated command has been removed. Use 'pcs stonith defaults update &lt;name&gt;=&lt;value&gt;...' if you only manage one set of defaults, or 'pcs stonith defaults set' if you manage several sets of defaults.</dd> 
<dt>disable</dt> 
<dd>Deprecated options <b>--brief</b>, <b>--no-strict</b>, <b>--safe</b> and <b>--simulate</b> have been removed.</dd> 
<dt>level add | clear | delete | remove</dt> 
<dd>Delimiting stonith devices with a comma is no longer allowed. <br/> Ambiguous syntax of 'pcs stonith level clear | delete | remove' is no longer supported.</dd> 
<dt>op defaults &lt;name&gt;=&lt;value&gt;...</dt> 
<dd>This deprecated command has been removed. Use 'pcs stonith op defaults update &lt;name&gt;=&lt;value&gt;...' if you only manage one set of defaults, or 'pcs stonith op defaults set' if you manage several sets of defaults.</dd>
</dl> <h3>tag</h3>
<dl> 
<dt>list</dt> 
<dd>This deprecated command has been removed. Use 'pcs tag config' instead.</dd>
</dl> <h2>CHANGES IN PCS-0.11</h2>
<p>This section summarizes the most important changes in commands done in pcs-0.11.x compared to pcs-0.10.x. For detailed description of current commands see above.</p> <h3>Legacy role names</h3>
<dl> 
<dt>Roles 'Master' and 'Slave' are deprecated and should not be used anymore. Instead, use 'Promoted' and 'Unpromoted', respectively. Similarly, <b>--master</b> has been deprecated and replaced with <b>--promoted</b>.</dt> 

</dl> <h3>cluster</h3>
<dl> 
<dt>uidgid rm</dt> 
<dd>This command has been replaced with 'pcs cluster uidgid delete' and 'pcs cluster uidgid remove'.</dd>
</dl> <h3>resource</h3>
<dl> 
<dt>move</dt> 
<dd>The 'pcs resource move' now automatically removes location constraint used for moving a resource. It is equivalent of 'pcs resource move <b>--autodelete</b>' from pcs-0.10.9. Legacy functionality of the 'resource move' command is still available as 'resource move-with-constraint &lt;resource id&gt;'.</dd> 
<dt>show <b>--full</b></dt> 
<dd>This command has been replaced with 'pcs resource config'.</dd> 
<dt>show <b>--groups</b></dt> 
<dd>This command has been replaced with 'pcs resource group list'.</dd> 
<dt>show</dt> 
<dd>This command has been replaced with 'pcs resource status'.</dd>
</dl> <h3>stonith</h3>
<dl> 
<dt>show <b>--full</b></dt> 
<dd>This command has been replaced with 'pcs stonith config'.</dd> 
<dt>show</dt> 
<dd>This command has been replaced with 'pcs stonith status'.</dd>
</dl> <h2>CHANGES IN PCS-0.10</h2>
<p>This section summarizes the most important changes in commands done in pcs-0.10.x compared to pcs-0.9.x. For detailed description of current commands see above.</p> <h3>acl</h3>
<dl> 
<dt>show</dt> 
<dd>The 'pcs acl show' command has been deprecated and will be removed. Please use 'pcs acl config' instead. Applicable in pcs-0.10.9 and newer.</dd>
</dl> <h3>alert</h3>
<dl> 
<dt>show</dt> 
<dd>The 'pcs alert show' command has been deprecated and will be removed. Please use 'pcs alert config' instead. Applicable in pcs-0.10.9 and newer.</dd>
</dl> <h3>cluster</h3>
<dl> 
<dt>auth</dt> 
<dd>The 'pcs cluster auth' command only authenticates nodes in a local cluster and does not accept a node list. The new command for authentication is 'pcs host auth'. It allows one to specify host names, addresses and pcsd ports.</dd> 
<dt>node add</dt> 
<dd>Custom node names and Corosync 3.x with knet are fully supported now, therefore the syntax has been completely changed. <br/> The <b>--device</b> and <b>--watchdog</b> options have been replaced with 'device' and 'watchdog' options, respectively.</dd> 
<dt>pcsd-status</dt> 
<dd>The 'pcs cluster pcsd-status' command has been deprecated and will be removed. Please use 'pcs pcsd status' or 'pcs status pcsd' instead. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>quorum</dt> 
<dd>This command has been replaced with 'pcs quorum'.</dd> 
<dt>remote-node add</dt> 
<dd>This command has been replaced with 'pcs cluster node add-guest'.</dd> 
<dt>remote-node remove</dt> 
<dd>This command has been replaced with 'pcs cluster node delete-guest' and its alias 'pcs cluster node remove-guest'.</dd> 
<dt>setup</dt> 
<dd>Custom node names and Corosync 3.x with knet are fully supported now, therefore the syntax has been completely changed. <br/> The <b>--name</b> option has been removed. The first parameter of the command is the cluster name now. <br/> The <b>--local</b> option has been replaced with <b>--corosync_conf &lt;path&gt;</b>.</dd> 
<dt>standby</dt> 
<dd>This command has been replaced with 'pcs node standby'.</dd> 
<dt>uidgid rm</dt> 
<dd>This command has been deprecated, use 'pcs cluster uidgid delete' or 'pcs cluster uidgid remove' instead.</dd> 
<dt>unstandby</dt> 
<dd>This command has been replaced with 'pcs node unstandby'.</dd> 
<dt>verify</dt> 
<dd>The <b>-V</b> option has been replaced with <b>--full</b>. <br/> To specify a filename, use the <b>-f</b> option.</dd>
</dl> <h3>constraint</h3>
<dl> 
<dt>list</dt> 
<dd>The 'pcs constraint list' command, as well as its variants 'pcs constraint [location | colocation | order | ticket] list', has been deprecated and will be removed. Please use 'pcs constraint [location | colocation | order | ticket] config' instead. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>show</dt> 
<dd>The 'pcs constraint show' command, as well as its variants 'pcs constraint [location | colocation | order | ticket] show', has been deprecated and will be removed. Please use 'pcs constraint [location | colocation | order | ticket] config' instead. Applicable in pcs-0.10.9 and newer.</dd>
</dl> <h3>pcsd</h3>
<dl> 
<dt>clear-auth</dt> 
<dd>This command has been replaced with 'pcs host deauth' and 'pcs pcsd deauth'.</dd>
</dl> <h3>property</h3>
<dl> 
<dt>list</dt> 
<dd>The 'pcs property list' command has been deprecated and will be removed. Please use 'pcs property config' instead. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>set</dt> 
<dd>The <b>--node</b> option is no longer supported. Use the 'pcs node attribute' command to set node attributes.</dd> 
<dt>show</dt> 
<dd>The <b>--node</b> option is no longer supported. Use the 'pcs node attribute' command to view node attributes. <br/> The 'pcs property show' command has been deprecated and will be removed. Please use 'pcs property config' instead. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>unset</dt> 
<dd>The <b>--node</b> option is no longer supported. Use the 'pcs node attribute' command to unset node attributes.</dd>
</dl> <h3>resource</h3>
<dl> 
<dt>create</dt> 
<dd>The 'master' keyword has been changed to 'promotable'.</dd> 
<dt>failcount reset</dt> 
<dd>The command has been removed as 'pcs resource cleanup' is doing exactly the same job.</dd> 
<dt>master</dt> 
<dd>This command has been replaced with 'pcs resource promotable'.</dd> 
<dt>show</dt> 
<dd>Previously, this command displayed either status or configuration of resources depending on the parameters specified. This was confusing, therefore the command was replaced by several new commands. To display resources status, run 'pcs resource' or 'pcs resource status'. To display resources configuration, run 'pcs resource config' or 'pcs resource config &lt;resource name&gt;'. To display configured resource groups, run 'pcs resource group list'.</dd>
</dl> <h3>status</h3>
<dl> 
<dt>groups</dt> 
<dd>This command has been replaced with 'pcs resource group list'.</dd>
</dl> <h3>stonith</h3>
<dl> 
<dt>level add | clear | delete | remove</dt> 
<dd>Delimiting stonith devices with a comma is deprecated, use a space instead. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>level clear</dt> 
<dd>Syntax of the command has been fixed so that it is not ambiguous any more. New syntax is 'pcs stonith level clear [target &lt;target&gt; | stonith &lt;stonith id&gt;...]'. Old syntax 'pcs stonith level clear [&lt;target&gt; | &lt;stonith ids&gt;]' is deprecated but still functional in pcs-0.10.x. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>level delete | remove</dt> 
<dd>Syntax of the command has been fixed so that it is not ambiguous any more. New syntax is 'pcs stonith level delete | remove [target &lt;target&gt;] [stonith &lt;stonith id&gt;]...'. Old syntax 'pcs stonith level delete | remove [&lt;target&gt;] [&lt;stonith id&gt;]...' is deprecated but still functional in pcs-0.10.x. Applicable in pcs-0.10.9 and newer.</dd> 
<dt>sbd device setup</dt> 
<dd>The <b>--device</b> option has been replaced with the 'device' option.</dd> 
<dt>sbd enable</dt> 
<dd>The <b>--device</b> and <b>--watchdog</b> options have been replaced with 'device' and 'watchdog' options, respectively.</dd> 
<dt>show</dt> 
<dd>Previously, this command displayed either status or configuration of stonith resources depending on the parameters specified. This was confusing, therefore the command was replaced by several new commands. To display stonith resources status, run 'pcs stonith' or 'pcs stonith status'. To display stonith resources configuration, run 'pcs stonith config' or 'pcs stonith config &lt;stonith name&gt;'.</dd>
</dl> <h3>tag</h3>
<dl> 
<dt>list</dt> 
<dd>The 'pcs tag list' command has been deprecated and will be removed. Please use 'pcs tag config' instead. Applicable in pcs-0.10.9 and newer.</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://clusterlabs.org/doc/</p>
<p><b>pcsd</b>(8), <b>pcs_snmp_agent</b>(8)</p>
<p><b><a href="/docs/linux/man/8-corosync_overview/">corosync_overview</a></b>(8), <b><a href="/docs/linux/man/5-votequorum/">votequorum</a></b>(5), <b><a href="/docs/linux/man/5-corosync-conf/">corosync.conf</a></b>(5), <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8), <b><a href="/docs/linux/man/8-corosync-qdevice-tool/">corosync-qdevice-tool</a></b>(8), <b><a href="/docs/linux/man/8-corosync-qnetd/">corosync-qnetd</a></b>(8), <b><a href="/docs/linux/man/8-corosync-qnetd-tool/">corosync-qnetd-tool</a></b>(8)</p>
<p><b>pacemaker-controld</b>(7), <b>pacemaker-fenced</b>(7), <b>pacemaker-schedulerd</b>(7), <b><a href="/docs/linux/man/8-crm_mon/">crm_mon</a></b>(8), <b><a href="/docs/linux/man/8-crm_report/">crm_report</a></b>(8), <b><a href="/docs/linux/man/8-crm_simulate/">crm_simulate</a></b>(8)</p>
<p><b><a href="/docs/linux/man/8-boothd/">boothd</a></b>(8), <b>sbd</b>(8)</p>
