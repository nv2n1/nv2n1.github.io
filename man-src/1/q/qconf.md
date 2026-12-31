---

title: "qconf(1)"
name: "qconf"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qconf/"
description: "qconf – Grid Engine Queue Configuration"
---

<p>qconf – Grid Engine Queue Configuration</p> <h2>SYNTAX</h2>
<p><b>qconf options</b></p> <h2>DESCRIPTION</h2>
<p><i>Qconf</i> allows the system administrator to add, delete, and modify the current Grid Engine configuration, including queue management, host management, complex management and user management. <i>Qconf</i> also allows you to examine the current queue configuration for existing queues.</p>
<p><i>Qconf</i> allows the use of the backslash, '\', character at the end of a line to indicate that the next line is a continuation of the current line. When displaying settings, such as the output of one of the <b>-s</b><i>*</i> options, <i>qconf</i> will break up long lines (lines greater than 80 characters) into smaller lines using backslash line continuation where possible. Lines will only be broken up at commas or whitespace. This feature can be disabled by setting the SGE_SINGLE_LINE environment variable.</p> <h2>OPTIONS</h2>
<p>Unless denoted otherwise, the following options and the corresponding operations are available to all users with a valid account.</p>

<dl> 
<dt><b>-Aattr</b> <i>obj_spec</i> <i>fname</i> <i>obj_instance</i>,...</dt> 
<dd>	<i>&lt;add to object attributes&gt;</i> <br/> Similar to <b>-aattr</b> (see below) but takes specifications for the object attributes to be enhanced from file named <i>fname</i>. As opposed to <b>-aattr</b>, multiple attributes can be enhanced. Their specification has to be listed in <i>fname</i> following the file format of the corresponding object (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for the queue, for example). <br/> Requires root or manager privileges.</dd> 
<dt><b>-Acal</b> <i>fname</i>	<i>&lt;add calendar&gt;</i></dt> 
<dd>Adds a new calendar definition to the Grid Engine environment. Calendars are used in Grid Engine for defining availability and unavailability schedules of queues. The format of a calendar definition is described in <i><a href="/docs/linux/man/5-calendar_conf/">calendar_conf</a></i>(5). <p>The calendar definition is taken from the file <i>fname</i>. Requires root or manager privileges.</p> </dd> 
<dt><b>-Ackpt</b> <i>fname</i>	<i>&lt;add checkpointing environment&gt;</i></dt> 
<dd>Add the checkpointing environment as defined in <i>fname</i> (see <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5)) to the list of supported checkpointing environments. Requires root or manager privileges.</dd> 
<dt><b>-Aconf</b> <i>fname_list</i>	<i>&lt;add configurations&gt;</i></dt> 
<dd>Add the configurations (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)) specified in the files in the comma-separated <i>fname_list</i>. The configuration is added for the host that is identical to the file name. <br/> Requires root or manager privileges.</dd> 
<dt><b>-Ae</b> <i>fname</i>	<i>&lt;add execution host&gt;</i></dt> 
<dd>Add the execution host defined in <i>fname</i> to the Grid Engine cluster. The format of the execution host specification is described in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Ahgrp</b> <i>fname</i>		<i>&lt;add host group configuration&gt;</i></dt> 
<dd>Add the host group configuration defined in <i>file</i>. The file format of <i>fname</i> must comply with the format specified in <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Arqs</b> <i>fname</i>	<i>&lt;add RQS configuration&gt;</i></dt> 
<dd>Add the resource quota set (RQS) defined in the file named <i>fname</i> to the Grid Engine cluster. Requires root or manager privileges.</dd> 
<dt><b>-Ap</b> <i>fname</i>	<i>&lt;add PE configuration&gt;</i></dt> 
<dd>Add the parallel environment (PE) defined in <i>fname</i> to the Grid Engine cluster. Requires root or manager privileges.</dd> 
<dt><b>-Aprj</b> <i>fname</i>	<i>&lt;add new project&gt;</i></dt> 
<dd>Adds the project description defined in <b>fname</b> to the list of registered projects (see <i><a href="/docs/linux/man/5-project/">project</a></i>(5)). Requires root or manager privileges.</dd> 
<dt><b>-Aq</b> <i>fname</i>	<i>&lt;add new queue&gt;</i></dt> 
<dd>Add the queue defined in <i>fname</i> to the Grid Engine cluster. Requires root or manager privileges.</dd> 
<dt><b>-Au</b> <i>fname</i>	<i>&lt;add an ACL&gt;</i></dt> 
<dd>Add the user access list (ACL) defined in file <b>fname</b> to Grid Engine. User lists are used for queue usage authentication. Requires root, manager, or operator privileges. The file format of <i>fname</i> must comply with the format specified in <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5).</dd> 
<dt><b>-Dattr</b> <i>obj_spec</i> <i>fname</i> <i>obj_instance</i>,...</dt> 
<dd>	<i>&lt;del. from object attribs&gt;</i> <br/> Similar to <b>-dattr</b> (see below) but the definition of the list attributes from which entries are to be deleted is contained in the file named <i>fname</i>. As opposed to <b>-dattr</b>, multiple attributes can be modified. Their specification has to be listed in <i>fname</i> following the file format of the corresponding object (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for the queue, for example). <br/> Requires root or manager privileges.</dd> 
<dt><b>-Mattr</b> <i>obj_spec fname obj_instance,...</i></dt> 
<dd>	<i>&lt;mod. object attributes&gt;</i> <br/> Similar to <b>-mattr</b> (see below) but takes specifications for the object attributes to be modified from file named <i>fname</i>. As opposed to <b>-mattr</b>, multiple attributes can be modified. Their specification has to be listed in <i>fname</i> following the file format of the corresponding object (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for the queue, for example). <br/> Requires root or manager privileges.</dd> 
<dt><b>-Mc</b> <i>fname</i>	<i>&lt;modify complex&gt;</i></dt> 
<dd>Overwrites the complex configuration with the contents of <i>fname</i>. The argument file must comply with the format specified in <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Mcal</b> <i>fname</i>	<i>&lt;modify calendar&gt;</i></dt> 
<dd>Overwrites the calendar definition as specified in <i>fname</i>. The argument file must comply with the format described in <i><a href="/docs/linux/man/5-calendar_conf/">calendar_conf</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Mckpt</b> <i>fname</i>	<i>&lt;modify ckpt. environment&gt;</i></dt> 
<dd>Overwrite an existing checkpointing environment with the definitions in <i>fname</i> (see <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5)). The name attribute in <i>fname</i> has to match an existing checkpointing environment. Requires root or manager privileges.</dd> 
<dt><b>-Mconf</b> <i>fname_list</i>	<i>&lt;modify configurations&gt;</i></dt> 
<dd>Modify the configurations (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)) specified in the files in the comma-separated <i>fname_list</i>. The configuration is modified for the host that is identical to the file name. <br/> Requires root or manager privileges.</dd> 
<dt><b>-Me</b> <i>fname</i>	<i>&lt;modify execution host&gt;</i></dt> 
<dd>Overwrites the execution host configuration for the specified host with the contents of <i>fname</i>, which must comply with the format defined in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5). Requires root or manager privilege.</dd> 
<dt><b>-Mhgrp</b> <i>fname</i>		<i>&lt;modify host group configuration&gt;</i></dt> 
<dd>Allows changing the host group configuration with a single command. All host group configuration entries contained in <b>fname</b> will be applied. Configuration entries not contained in <b>fname</b> will be deleted. The file format of <i>fname</i> must comply to the format specified in <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Mrqs</b> <i>fname [mrqs_name]</i>	<i>&lt;modify RQS configuration&gt;</i></dt> 
<dd>Same as <b>-mrqs</b> (see below) but instead of invoking an editor to modify the RQS configuration, the file <i>fname</i> is considered to contain a changed configuration. The name of the rule set in <i>fname</i> must be the same as <b>rqs_name</b>. If <b>rqs_name</b> is not set, all rule sets are overwritten by the rule sets in <i>fname</i> Refer to <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5) for details on the RQS configuration format. Requires root or manager privileges.</dd> 
<dt><b>-Mp</b> <i>fname</i>	<i>&lt;modify PE configuration&gt;</i></dt> 
<dd>Same as <b>-mp</b> (see below) but instead of invoking an editor to modify the PE configuration the file <i>fname</i> is considered to contain a changed configuration. Refer to <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5) for details on the PE configuration format. Requires root or manager privilege.</dd> 
<dt><b>-Mprj</b> <i>fname</i>	<i>&lt;modify project configuration&gt;</i></dt> 
<dd>Same as <b>-mprj</b> (see below) but instead of invoking an editor to modify the project configuration the file <i>fname</i> is considered to contain a changed configuration. Refer to <i><a href="/docs/linux/man/5-project/">project</a></i>(5) for details on the project configuration format. Requires root or manager privilege.</dd> 
<dt><b>-Mq</b> <i>fname</i>	<i>&lt;modify queue configuration&gt;</i></dt> 
<dd>Same as <b>-mq</b> (see below) but instead of invoking an editor to modify the queue configuration the file <i>fname</i> is considered to contain a changed configuration. Refer to <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for details on the queue configuration format. Requires root or manager privilege.</dd> 
<dt><b>-Msconf</b> <i>fname</i>	<i>&lt;modify scheduler configuration from fname&gt;</i></dt> 
<dd>The current scheduler configuration (see <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5)) is overridden with the configuration specified in the file. Requires root or manager privilege.</dd> 
<dt><b>-Mstree </b><i>fname</i><b>	</b><i>&lt;modify share tree&gt;</i><b></b></dt> 
<dd>Modifies the definition of the share tree (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). The modified sharetree is read from file <i>fname</i>. Requires root or manager privileges.</dd> 
<dt><b>-Mu </b><i>fname</i><b>	</b><i>&lt;modify ACL&gt;</i><b></b></dt> 
<dd>Takes the user access list (ACL) defined in <i>fname</i> to overwrite any existing ACL with the same name. See <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5) for information on the ACL configuration format. Requires root or manager privilege.</dd> 
<dt><b>-Muser </b><i>fname</i><b>	</b><i>&lt;modify user&gt;</i><b></b></dt> 
<dd>Modify the user defined in <i>fname</i> in the Grid Engine cluster. The format of the user specification is described in <i><a href="/docs/linux/man/5-user/">user</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-Rattr</b> <i>obj_spec</i> <i>fname</i> <i>obj_instance,...</i></dt> 
<dd>	<i>&lt;replace object attribs&gt;</i> <br/> Similar to <b>-rattr</b> (see below) but the definition of the list attributes whose content is to be replaced is contained in the file named <i>fname</i>. As opposed to <b>-rattr</b>, multiple attributes can be modified. Their specification has to be listed in <i>fname</i> following the file format of the corresponding object (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for the queue, for example). <br/> Requires root/manager privileges.</dd> 
<dt><b>-aattr</b> <i>obj_spec</i> <i>attr_name</i> <i>val</i> <i>obj_instance</i>,...<i></i></dt> 
<dd>	<i>&lt;add to object attributes&gt;</i> <br/> Allows adding specifications to a single configuration list attribute in multiple instances of an object with a single command. Currently supported object types are queues, hosts, host groups, parallel environments, resource quota sets, users, projects, calendars, and checkpointing interface configurations, specified respectively as <b>queue</b>, <b>exechost</b>, <b>hostgroup</b>, <b>pe</b>, <b>resource_quota</b>, <b>user</b>, <b>project</b>, <b>calender</b>, <b>userset</b>, or <b>ckpt</b> in <i>obj_spec</i>. For the <i>obj_spec</i> <b>queue</b> the <i>obj_instance</i> can be a cluster queue name, a queue domain name or a queue instance name. Find more information concerning different queue names in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5). Depending on the type of the <i>obj_instance</i>, this adds to the cluster queues attribute sublist the cluster queue's implicit default configuration value or the queue domain configuration value or queue instance configuration value. The queue <b>load_thresholds</b> parameter is an example of a list attribute. With the <b>-aattr</b> option, entries can be added to such lists, while they can be deleted with <b>-dattr</b>, modified with <b>-mattr</b>, and replaced with <b>-rattr</b>. <br/> For the <i>obj_spec</i> <i>rqs</i> the <i>obj_instance</i> is a unique identifier for a specific rule. The identifier consists of a rule-set name and either the number of the rule in the list, or the name of the rule, separated by a &quot;/&quot;. <br/> The name of the configuration attribute to be enhanced is specified with <i>attr_name</i> followed by <i>val</i> as a <i>name</i>=<i>value</i> pair. The space-separated list of object instances (e.g., the list of queues) to which the changes have to be applied are specified at the end of the command. <br/> The following restriction applies: For the <i>exechost</i> object the <b>load_values</b> attribute cannot be modified (see <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5)). <br/> Requires root or manager privileges.</dd> 
<dt><b>-acal</b> <i>calendar_name</i>	<i>&lt;add calendar&gt;</i></dt> 
<dd>Adds a new calendar definition to the Grid Engine environment. Calendars are used in Grid Engine for defining availability and unavailability schedules of queues. The format of a calendar definition is described in <i><a href="/docs/linux/man/5-calendar_conf/">calendar_conf</a></i>(5). <p>With the calendar name given in the option argument, <i>qconf</i> will open a temporary file and start up the text editor indicated by the environment variable EDITOR (default <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) if EDITOR is not set). After entering the calendar definition and closing the editor the new calendar is checked and registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root/manager privileges.</p> </dd> 
<dt><b>-ackpt</b> <i>ckpt_name</i>	<i>&lt;add checkpointing environment&gt;</i></dt> 
<dd>Adds a checkpointing environment under the name <b>ckpt_name</b> to the list of checkpointing environments maintained by Grid Engine and to be usable to submit checkpointing jobs (see <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5) for details on the format of a checkpointing environment definition). <i>Qconf</i> retrieves a default checkpointing environment configuration and executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or $EDITOR if the EDITOR environment variable is set) to allow you to customize the checkpointing environment configuration. Upon exit from the editor, the checkpointing environment is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root/manager privileges.</dd> 
<dt><b>-aconf</b> <i>host</i>,...	<i>&lt;add configuration&gt;</i></dt> 
<dd>Successively adds configurations (see <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5)) For the hosts in the comma-separated host list. For each host, an editor ($EDITOR, if defined, or <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1)) is invoked and the configuration for the host can be entered. The configuration is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) after saving the file and quitting the editor. <br/> Requires root or manager privileges.</dd> 
<dt><b>-ae</b> [<i>host_template</i>]	<i>&lt;add execution host&gt;</i></dt> 
<dd>Adds a host to the list of Grid Engine execution hosts. If a queue is configured on a host this host is automatically added to the Grid Engine execution host list. Adding execution hosts explicitly offers the advantage to be able to specify parameters like load scale values with the registration of the execution host. However, these parameters can be modified (from their defaults) at any later time via the <b>-me</b> option described below. <br/> If the <i>host_template</i> argument is present, <i>qconf</i> retrieves the configuration of the specified execution host from <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) or a generic template otherwise. The template is then stored in a file and <i>qconf</i> executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or the editor indicated by $EDITOR if the EDITOR environment variable is set) to change the entries in the file. The format of the execution host specification is described in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5). When the changes are saved in the editor and the editor is quit the new execution host is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root/manager privileges.</dd> 
<dt><b>-ah</b> <i>hostname,...</i>	<i>&lt;add administrative host&gt;</i></dt> 
<dd>Adds hosts <i>hostname</i> to the Grid Engine trusted host list (a host must be in this list to execute administrative Grid Engine commands, the sole exception to this being the execution of <i>qconf</i> on the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) node). The default Grid Engine installation procedures usually add all designated execution hosts (see the <b>-ae</b> option above) to the Grid Engine trusted host list automatically. Requires root or manager privileges.</dd> 
<dt><b>-ahgrp</b> <i>group</i>		<i>&lt;add host group configuration&gt;</i></dt> 
<dd>Adds a new host group with the name specified in <i>group</i>. This command invokes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable). The new host group entry is registered after changing the entry and exiting the editor. Requires root or manager privileges.</dd> 
<dt><b>-arqs</b> [<i>rqs_name</i>]	<i>&lt;add new RQS&gt;</i></dt> 
<dd>Adds one or more <i>Resource Quota Set</i> (RQS) description under the names <i>rqs_name</i> to the list of RQSs maintained by Grid Engine. (See <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5) for details on the format of an RQS definition.) <i>Qconf</i> retrieves a default RQS configuration and executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or $EDITOR if the EDITOR environment variable is set) to allow you to customize the RQS configuration. Upon exit from the editor, the RQS is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root or manager privileges.</dd> 
<dt><b>-am</b> <i>user</i>,...	<i>&lt;add managers&gt;</i></dt> 
<dd>Adds the indicated users to the Grid Engine manager list. Requires root or manager privileges. <br/> Managers have full access to the Grid Engine configuration and operational features. Superusers on administration hosts have manager privileges by default.</dd> 
<dt><b>-ao</b> <i>user</i>,...	<i>&lt;add operators&gt;</i></dt> 
<dd>Adds the indicated users to the Grid Engine operator list. Requires root or manager privileges. <br/> Operators have the same privileges as managers except that they cannot make configuration changes.</dd> 
<dt><b>-ap</b> <i>pe_name</i>	<i>&lt;add new PE&gt;</i></dt> 
<dd>Adds a <i>Parallel Environment</i> (PE) description under the name <b>pe_name</b> to the list of PEs maintained by Grid Engine and to be usable to submit parallel jobs (see <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5) for details on the format of a PE definition). <i>Qconf</i> retrieves a default PE configuration and executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or $EDITOR if the EDITOR environment variable is set) to allow you to customize the PE configuration. Upon exit from the editor, the PE is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root/manager privileges.</dd> 
<dt><b>-at</b> <i>thread_name</i> <i>&lt;activates thread in master&gt;</i></dt> 
<dd>Activates an additional thread in the master process. <i>thread_name</i> can be either &quot;scheduler&quot; or &quot;jvm&quot;. The corresponding thread is only started when it is not already running. There may be only one scheduler and only one JVM thread in the master process at the same time.</dd> 
<dt><b>-aprj</b>	<i>&lt;add new project&gt;</i></dt> 
<dd>Adds a project description to the list of registered projects (see <i><a href="/docs/linux/man/5-project/">project</a></i>(5)). <i>Qconf</i> retrieves a template project configuration and executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or $EDITOR if the EDITOR environment variable is set) to allow you to customize the new project. Upon exit from the editor, the template is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root or manager privileges.</dd> 
<dt><b>-aq</b> [<i>queue_name</i>]	<i>&lt;add new queue&gt;</i></dt> 
<dd><i>Qconf</i> retrieves the default queue configuration (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)) and executes <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) (or $EDITOR if the EDITOR environment variable is set) to allow you to customize the queue configuration. Upon exit from the editor, the queue is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). A minimal configuration requires only that the queue name and queue hostlist be set. Requires root or manager privileges.</dd> 
<dt><b>-as</b> <i>hostname</i>,...	<i>&lt;add submit hosts&gt;</i></dt> 
<dd>Add hosts <b>hostname</b> to the list of hosts allowed to submit Grid Engine jobs and control their behavior only. Requires root or manager privileges.</dd> 
<dt><b>-astnode</b> <i>node_path</i><b>=</b><i>shares</i>,...	<i>&lt;add share tree node&gt;</i></dt> 
<dd>Adds the specified share tree node(s) to the share tree (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). The <i>node_path</i> is a hierarchical path ([<b>/</b>]<i>node_name</i>[[<b>/.</b>]<i>node_name</i>...]) specifying the location of the new node in the share tree. The base name of the node_path is the name of the new node. The node is initialized to the number of specified shares. Requires root or manager privileges.</dd> 
<dt><b>-astree</b>	<i>&lt;add share tree&gt;</i></dt> 
<dd>Adds the definition of a share tree to the system (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). A template share tree is retrieved and an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) is invoked for modifying the share tree definition. Upon exiting the editor, the modification is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root or manager privileges.</dd> 
<dt><b>-Astree</b> <i>fname</i>	<i>&lt;add share tree&gt;</i></dt> 
<dd>Adds the definition of a share tree to the system (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)) from the file <i>fname</i>. Requires root or manager privileges.</dd> 
<dt><b>-au</b> <i>user</i>,... <i>acl_name</i>,...	<i>&lt;add users to ACLs&gt;</i></dt> 
<dd>Adds users to Grid Engine user access lists (ACLs). User lists are used for queue usage authentication. Requires root/manager/operator privileges. <br/> Users can submit jobs and run them if they have access to a submit host and and execution host, but cannot affect the Grid Engine configuration or operation (other than altering or deleting their own jobs).</dd> 
<dt><b>-Auser</b> <i>fname</i>	<i>&lt;add user&gt;</i></dt> 
<dd>Add the user defined in <i>fname</i> to the Grid Engine cluster. The format of the user specification is described in <i><a href="/docs/linux/man/5-user/">user</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-auser</b>	<i>&lt;add user&gt;</i></dt> 
<dd>Adds a user to the list of registered users (see <i><a href="/docs/linux/man/5-user/">user</a></i>(5)). This command invokes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) for a template user. The new user is registered after changing the entry and exiting the editor. Requires root or manager privileges.</dd> 
<dt><b>-bonsai</b>	<i>&lt;human-readable sharetree&gt;</i></dt> 
<dd>Shows a textual tree layout of the share tree analogous to the graphical view in <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1). <b>-sstree</b> shows the same information in a less-readable (linearized) form.</dd> 
<dt><b>-clearusage</b> [<i>user_list</i>]	<i>&lt;clear sharetree usage&gt;</i></dt> 
<dd>Clears usage from the sharetree, either just for <i>user_list</i> or for all users and projects if <i>user_list</i> isn't supplied. All specified usage will be set to zero.</dd> 
<dt><b>-cq</b> <i>wc_queue_list</i>	<i>&lt;clean queue&gt;</i></dt> 
<dd>Cleans queue of jobs which haven't been reaped. (Actually purges jobs remaining on the queue.) Primarily a development tool. Requires root/manager/operator privileges. Find a description of <i>wc_queue_list</i> in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-dattr</b> <i>obj_spec</i> <i>attr_name</i> <i>val</i> <i>obj_instance</i>,...</dt> 
<dd>	<i>&lt;delete in object attribs&gt;</i> <br/> Allows deleting specifications in a single configuration list attribute in multiple instances of an object with a single command. Find more information concerning <i>obj_spec</i> and <i>obj_instance</i> in the description of <b>-aattr</b>.</dd> 
<dt><b>-dcal</b> <i>calendar_name</i>,...	<i>&lt;delete calendar&gt;</i></dt> 
<dd>Deletes the specified calendar definition from Grid Engine. Requires root/manager privileges.</dd> 
<dt><b>-dckpt</b> <i>ckpt_name</i>	<i>&lt;delete checkpointing environment&gt;</i></dt> 
<dd>Deletes the specified checkpointing environment. Requires root/manager privileges.</dd> 
<dt><b>-dconf</b> <i>host</i>,...	<i>&lt;delete local configuration&gt;</i></dt> 
<dd>The local configuration entries for the specified hosts are deleted from the configuration list. Requires root or manager privilege.</dd> 
<dt><b>-de</b> <i>host_name</i>,...	<i>&lt;delete execution host&gt;</i></dt> 
<dd>Deletes hosts from the Grid Engine execution host list. Requires root or manager privileges.</dd> 
<dt><b>-dh</b> <i>host_name</i>,...	<i>&lt;delete administrative host&gt;</i></dt> 
<dd>Deletes hosts from the Grid Engine trusted host list. The host on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is currently running cannot be removed from the list of administrative hosts. Requires root or manager privileges.</dd> 
<dt><b>-dhgrp</b> <i>group</i>	<i>&lt;delete host group configuration&gt;</i></dt> 
<dd>Deletes host group configuration with the name specified in <b>group.</b> Requires root or manager privileges.</dd> 
<dt><b>-drqs</b> <i>rqs_name_list</i>	<i>&lt;delete RQS&gt;</i></dt> 
<dd>Deletes the specified resource quota sets (RQS). Requires root or manager privileges.</dd> 
<dt><b>-dm</b> <i>user</i>[,<i>user</i>,...]	<i>&lt;delete managers&gt;</i></dt> 
<dd>Deletes managers from the manager list. Requires root or manager privileges. It is not possible to delete the admin user or the user root from the manager list.</dd> 
<dt><b>-do</b> <i>user</i>[,<i>user</i>,...]	<i>&lt;delete operators&gt;</i></dt> 
<dd>Deletes operators from the operator list. Requires root or manager privileges. It is not possible to delete the admin user or the user root from the operator list.</dd> 
<dt><b>-dp</b> <i>pe_name</i>	<i>&lt;delete parallel environment&gt;</i></dt> 
<dd>Deletes the specified parallel environment (PE). Requires root or manager privileges.</dd> 
<dt><b>-dprj</b> <i>project</i>,...	<i>&lt;delete projects&gt;</i></dt> 
<dd>Deletes the specified project(s). Requires root/manager privileges.</dd> 
<dt><b>-dq</b> <i>queue_name</i>,...	<i>&lt;delete queue&gt;</i></dt> 
<dd>Removes the specified queue(s), which must be empty. Requires root or manager privileges.</dd> 
<dt><b>-ds</b> <i>host_name</i>,...	<i>&lt;delete submit host&gt;</i></dt> 
<dd>Deletes hosts from the Grid Engine submit host list. Requires root or manager privileges.</dd> 
<dt><b>-dstnode</b> <i>node_path</i>,...	<i>&lt;delete share tree node&gt;</i></dt> 
<dd>Deletes the specified share tree node(s). The <i>node_path</i> is a hierarchical path ([<b>/</b><i>]node_name</i>[[<b>/.</b><i>]node_name</i>...]) specifying the location of the node to be deleted in the share tree. Requires root or manager privileges.</dd> 
<dt><b>-dstree</b>	<i>&lt;delete share tree&gt;</i></dt> 
<dd>Deletes the current share tree. Requires root or manager privileges.</dd> 
<dt><b>-du</b> <i>user</i>,... <i>acl_name</i>,...	<i>&lt;delete users from ACL&gt;</i></dt> 
<dd>Deletes one or more users from one or more Grid Engine user access lists (ACLs). Requires root/manager/operator privileges.</dd> 
<dt><b>-dul</b> <i>acl_name</i>,...	<i>&lt;delete user lists&gt;</i></dt> 
<dd>Deletes one or more user lists from the system. Requires root/manager/operator privileges.</dd> 
<dt><b>-duser</b> <i>user</i>,...	<i>&lt;delete users&gt;</i></dt> 
<dd>Deletes the specified user(s) from the list of registered users. Requires root or manager privileges.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints a listing of all options.</dd> 
<dt><b>-k</b>{<b>m</b>|<b>s</b>|<b>e</b>[<b>j</b>] {<i>host</i>,...|<b>all</b>}}	<i>&lt;shutdown Grid Engine&gt;</i></dt> 
<dd><b>Note:</b> The <b>-ks</b> switch is deprecated and may be removed in future release. Please use the <b>-kt</b> switch instead. <br/> Used to shutdown Grid Engine components (daemons). In the form <b>-km</b> <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is forced to terminate in a controlled fashion. In the same way the <b>-ks</b> switch causes termination of the scheduler thread. Shutdown of running <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) processes currently registered is initiated by the <b>-ke</b> option. If <b>-kej</b> is specified instead, all jobs running on the execution hosts are aborted prior to termination of the corresponding <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8). The comma-separated host list specifies the execution hosts to be addressed by the <b>-ke</b> and <b>-kej</b> option. If the keyword <b>all</b> is specified instead of a host list, all running <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) processes are shutdown. Job abortion, initiated by the <b>-kej</b> option will result in <b>dr</b> state for all running jobs until <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is running again. <br/> Requires root or manager privileges.</dd> 
<dt><b>-kt</b> <i>thread_name</i> <i>&lt;terminate master thread&gt;</i></dt> 
<dd>Terminates a thread in the master process. Currently it is only supported to shutdown the &quot;scheduler&quot; and the &quot;jvm&quot; thread. The command will only be successful if the corresponding thread is running.</dd> 
<dt><b>-kec</b> {<i>id</i>,...|<b>all</b>}	<i>&lt;kill event client&gt;</i></dt> 
<dd>Used to shutdown event clients registered at <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). The comma-separated event client list specifies the event clients to be addressed by the <b>-kec</b> option. If the keyword <b>all</b> is specified instead of an event client list, all running event clients except special clients like the scheduler thread are terminated. Requires root or manager privilege.</dd> 
<dt><b>-mattr</b> <i>obj_spec</i> <i>attr_name</i> <i>val</i> <i>obj_instance</i>,...</dt> 
<dd>	<i>&lt;modify object attributes&gt;</i> <br/> Allows changing a single configuration attribute in multiple instances of an object with a single command. Find more information concerning <i>obj_spec</i> and <i>obj_instance</i> in the description of <b>-aattr</b>.</dd> 
<dt><b>-mc</b>	<i>&lt;modify complex&gt;</i></dt> 
<dd>The complex configuration (see <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5)) is retrieved, an editor is executed (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) and the changed complex configuration is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) upon exit of the editor. Requires root or manager privilege.</dd> 
<dt><b>-mcal</b> <i>calendar_name</i>	<i>&lt;modify calendar&gt;</i></dt> 
<dd>The specified calendar definition (see <i><a href="/docs/linux/man/5-calendar_conf/">calendar_conf</a></i>(5)) is retrieved, an editor is executed (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) and the changed calendar definition is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) upon exit of the editor. Requires root or manager privilege.</dd> 
<dt><b>-mckpt</b> <i>ckpt_name</i>	<i>&lt;modify checkpointing environment&gt;</i></dt> 
<dd>Retrieves the current configuration for the specified checkpointing environment, executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the new configuration with the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Refer to <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5) for details on the checkpointing environment configuration format. Requires root or manager privilege.</dd> 
<dt><b>-mconf</b> [<i>host</i>,...|<b>global</b>]	<i>&lt;modify configuration&gt;</i></dt> 
<dd>The configuration for the specified host is retrieved, an editor is executed (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) and the changed configuration is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) upon exit of the editor. If the optional <i>host</i> argument is omitted, or if the special host name <b>global</b> is specified, the global configuration is modified. The format of the configuration is described in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5). <br/> Requires root or manager privilege.</dd> 
<dt><b>-me</b> <i>hostname</i>	<i>&lt;modify execution host&gt;</i></dt> 
<dd>Retrieves the current configuration for the specified execution host, executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the changed configuration with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) upon exit from the editor. The format of the execution host configuration is described in <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5). Requires root or manager privilege.</dd> 
<dt><b>-mhgrp</b> <i>group</i>	<i>&lt;modify host group configuration&gt;</i></dt> 
<dd>The host group entries for the host group specified in <b>group</b> are retrieved and an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) is invoked for modifying the host group configuration. By closing the editor, the modification is registered. The format of the host group configuration is described in <i><a href="/docs/linux/man/5-hostgroup/">hostgroup</a></i>(5). Requires root or manager privileges.</dd> 
<dt><b>-mrqs</b> [<i>rqs_name</i>]	<i>&lt;modify RQS configuration&gt;</i></dt> 
<dd>Retrieves the resource quota set (RQS)configuration defined in <i>rqs_name</i>, or if <i>rqs_name</i> is not given, retrieves all resource quota sets, executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the new configuration with the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Refer to <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5) for details on the RQS configuration format. Requires root or manager privilege.</dd> 
<dt><b>-mp</b> <i>pe_name</i>	<i>&lt;modify PE configuration&gt;</i></dt> 
<dd>Retrieves the current configuration for the specified <i>parallel environment</i> (PE), executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the new configuration with the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Refer to <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5) for details on the PE configuration format. Requires root or manager privilege.</dd> 
<dt><b>-mprj</b> <i>project</i>	<i>&lt;modify project&gt;</i></dt> 
<dd>Data for the specific project is retrieved (see <i><a href="/docs/linux/man/5-project/">project</a></i>(5)) and an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) is invoked for modifying the project definition. Upon exiting the editor, the modification is registered. Requires root or manager privileges.</dd> 
<dt><b>-mq</b> <i>queuename</i>	<i>&lt;modify queue configuration&gt;</i></dt> 
<dd>Retrieves the current configuration for the specified queue, executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the new configuration with the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Refer to <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) for details on the queue configuration format. Requires root or manager privilege.</dd> 
<dt><b>-msconf</b>	<i>&lt;modify scheduler configuration&gt;</i></dt> 
<dd>The current scheduler configuration (see <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5)) is retrieved, an editor is executed (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) and the changed configuration is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) upon exit of the editor. Requires root or manager privilege.</dd> 
<dt><b>-mstnode</b> <i>node_path</i><b>=</b><i>shares</i>,...	<i>&lt;modify share tree node&gt;</i></dt> 
<dd>Modifies the specified share tree node(s) in the share tree (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). The <i>node_path</i> is a hierarchical path (<i>[fB/</i>]<i>node_name</i>[[<b>/.</b>]<i>node_name</i>...]) specifying the location of an existing node in the share tree. The node is set to the number of specified <i>shares</i>. Requires root or manager privileges.</dd> 
<dt><b>-mstree</b>	<i>&lt;modify share tree&gt;</i></dt> 
<dd>Modifies the definition of the share tree (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). The present share tree is retrieved and an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by $EDITOR) is invoked for modifying the share tree definition. Upon exiting the editor, the modification is registered with <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). Requires root or manager privileges.</dd> 
<dt><b>-mu</b> <i>acl_name</i>	<i>&lt;modify user access lists&gt;</i></dt> 
<dd>Retrieves the current configuration for the specified user access list, executes an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) and registers the new configuration with the <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8). The format of the configuration must comply with the format specified in <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5). Requires root or manager privilege.</dd> 
<dt><b>-muser</b> <i>user</i>	<i>&lt;modify user&gt;</i></dt> 
<dd>Data for the specific user is retrieved (see <i><a href="/docs/linux/man/5-user/">user</a></i>(5)) and an editor (either <i><a href="/docs/linux/man/1-vi/">vi</a></i>(1) or the editor indicated by the EDITOR environment variable) is invoked for modifying the user definition. Upon exiting the editor, the modification is registered. Requires root or manager privileges.</dd> 
<dt><b>-purge</b> <i>queue</i> <i>attr_nm</i>,... <i>obj_spec</i></dt> 
<dd>	<i>&lt;purge divergent attribute settings&gt;</i> <br/> Delete the values of the attributes defined in <i>attr_nm</i> from the object defined in <i>obj_spec</i>. <i>obj_spec</i> can be &quot;queue_instance&quot; or &quot;queue_domain&quot;. The names of the attributes are described in <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5). <br/> This operation only works on a single queue instance or domain. It cannot be used on a cluster queue. In the case where the <i>obj_spec</i> is &quot;queue@@hostgroup&quot;, the attribute values defined in <i>attr_nm</i> which are set for the indicated hostgroup are deleted, but not those which are set for the hosts contained by that hostgroup. If the <i>attr_nm</i> is '<b>*</b>', all attribute values set for the given queue instance or domain are deleted. <br/> The main difference between <b>-dattr</b> and <b>-purge</b> is that <b>-dattr</b> removes a value from a single list attribute, whereas <b>-purge</b> removes one or more overriding attribute settings from a cluster queue configuration. With <b>-purge</b>, the entire attribute is deleted for the given queue instance or queue domain.</dd> 
<dt><b>-rattr</b> <i>obj_spec</i> <i>attr_name</i> <i>val</i> <i>obj_instance</i>,...</dt> 
<dd>	<i>&lt;replace object attributes&gt;</i> <br/> Allows replacing a single configuration list attribute in multiple instances of an object with a single command. Find more information concerning <i>obj_spec</i> and <i>obj_instance</i> in the description of <b>-aattr</b>. <br/> Requires root or manager privilege.</dd> 
<dt><b>-rsstnode</b> <i>node_path</i>,...	<i>&lt;show share tree node&gt;</i></dt> 
<dd>Recursively shows the name and shares of the specified share tree node(s) and the names and shares of its child nodes (not showing leaves). See <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5).) The <i>node_path</i> is a hierarchical path ([<b>/</b>]<i>node_name</i>[{<b>/</b>|<b>.</b>}<i>node_name</i>...]) specifying the location of a node in the share tree.</dd> 
<dt><b>-sc</b>	<i>&lt;show complexes&gt;</i></dt> 
<dd>Display the complex configuration.</dd> 
<dt><b>-scal</b> <i>calendar_name</i>	<i>&lt;show calendar&gt;</i></dt> 
<dd>Display the configuration of the specified calendar.</dd> 
<dt><b>-scall</b>	<i>&lt;show calendar list&gt;</i></dt> 
<dd>Show a list of all calendars currently defined.</dd> 
<dt><b>-sckpt</b> <i>ckpt_name</i>	<i>&lt;show checkpointing environment&gt;</i></dt> 
<dd>Display the configuration of the specified checkpointing environment.</dd> 
<dt><b>-sckptl</b>	<i>&lt;show checkpointing environment list&gt;</i></dt> 
<dd>Show a list of the names of all checkpointing environments currently configured.</dd> 
<dt><b>-sconf</b> [<i>host</i>,...|<b>global</b>]	<i>&lt;show configuration&gt;</i></dt> 
<dd>Print the global or local (host specific) configuration. If the optional comma-separated host list argument is omitted, or the special string <b>global</b> is given, the global configuration is displayed. The configuration in effect on a certain host is the merger of the global configuration and the host specific local configuration. The format of the configuration is described in <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5).</dd> 
<dt><b>-sconfl</b>	<i>&lt;show configuration list&gt;</i></dt> 
<dd>Display a list of hosts for which configurations are available. The special host name <b>global</b> refers to the global configuration.</dd> 
<dt><b>-sds</b>	<i>&lt;show detached settings&gt;</i></dt> 
<dd>Displays detached settings in the cluster configuration (see <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5)).</dd> 
<dt><b>-se</b> <i>hostname</i>	<i>&lt;show execution host&gt;</i></dt> 
<dd>Displays the definition of the specified execution host.</dd> 
<dt><b>-sel</b>	<i>&lt;show execution hosts&gt;</i></dt> 
<dd>Displays the Grid Engine execution host list.</dd> 
<dt><b>-secl</b>	<i>&lt;show event clients&gt;</i></dt> 
<dd>Displays the Grid Engine event client list.</dd> 
<dt><b>-sh</b>	<i>&lt;show administrative hosts&gt;</i></dt> 
<dd>Displays the Grid Engine administrative host list.</dd> 
<dt><b>-shgrp</b> <i>group</i>		<i>&lt;show host group configuration&gt;</i></dt> 
<dd>Displays the host group entries for the group specified in <i>group</i>.</dd> 
<dt><b>-shgrpl</b>		<i>&lt;show host group lists&gt;</i></dt> 
<dd>Displays a name list of all currently defined host groups which have a valid host group configuration.</dd> 
<dt><b>-shgrp_tree</b> <i>group</i>	<i>&lt;show host group tree&gt;</i></dt> 
<dd>Shows a tree like structure of the host group.</dd> 
<dt><b>-shgrp_resolved</b> <i>group</i>	<i>&lt;show host group hosts&gt;</i></dt> 
<dd>Shows a list of all hosts which are part of the definition of host group. If the host group definition contains sub host groups than also these groups are resolved and the hostnames are printed.</dd> 
<dt><b>-srqs</b> [<i>rqs_name_list</i>]	<i>&lt;show RQS configuration&gt;</i></dt> 
<dd>Show the definition of the resource quota sets (RQS) specified by the argument.</dd> 
<dt><b>-srqsl</b>	<i>&lt;show RQS-list&gt;</i></dt> 
<dd>Show a list of all currently defined resource quota sets (RQSs).</dd> 
<dt><b>-sm</b>	<i>&lt;show managers&gt;</i></dt> 
<dd>Displays the managers list.</dd> 
<dt><b>-so</b>	<i>&lt;show operators&gt;</i></dt> 
<dd>Displays the operator list.</dd> 
<dt><b>-sobjl</b> <i>obj_spec</i> <i>attr_name</i> <i>val</i>	<i>&lt;show object list&gt;</i></dt> 
<dd>Shows a list of all configuration objects for which <i>val</i> matches at least one configuration value of the attributes whose name matches <i>attr_name</i>. <p><i>obj_spec</i> can be &quot;queue&quot; or &quot;queue_domain&quot; or &quot;queue_instance&quot; or &quot;exechost&quot;. Note: When &quot;queue_domain&quot; or &quot;queue_instance&quot; is specified as <i>obj_spec</i>, matching is only done with the attribute overridings concerning the host group or the execution host. In this case queue domain names resp. queue instances are returned.</p> <p><i>attr_name</i> can be any of the configuration file keywords listed in <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5) or <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5). Also wildcards can be used to match multiple attributes.</p> <p><i>val</i> can be an arbitrary string or a wildcard expression.</p> </dd> 
<dt><b>-sp</b> <i>pe_name</i>	<i>&lt;show PE configuration&gt;</i></dt> 
<dd>Show the definition of the <i>parallel environment</i> (PE) specified by the argument.</dd> 
<dt><b>-spl</b>	<i>&lt;show PE-list&gt;</i></dt> 
<dd>Show a list of all currently defined parallel environments (PEs).</dd> 
<dt><b>-sprj</b> <i>project</i>	<i>&lt;show project&gt;</i></dt> 
<dd>Shows the definition of the specified project (see <i><a href="/docs/linux/man/5-project/">project</a></i>(5)).</dd> 
<dt><b>-sprjl</b>	<i>&lt;show project list&gt;</i></dt> 
<dd>Shows the list of all currently defined projects.</dd> 
<dt><b>-sq</b> <i>wc_queue_list</i>	&lt;show queues&gt;</dt> 
<dd>Displays one or multiple cluster queues or queue instances. A description of <i>wc_queue_list</i> can be found in <i><a href="/docs/linux/man/5-sge_types/">sge_types</a></i>(5).</dd> 
<dt><b>-sql</b>	<i>&lt;show queue list&gt;</i></dt> 
<dd>Show a list of all currently defined cluster queues.</dd> 
<dt><b>-ss</b>	<i>&lt;show submit hosts&gt;</i></dt> 
<dd>Displays the Grid Engine submit host list.</dd> 
<dt><b>-ssconf</b>	<i>&lt;show scheduler configuration&gt;</i></dt> 
<dd>Displays the current scheduler configuration in the format explained in <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5).</dd> 
<dt><b>-sstnode</b> <i>node_path,...</i>	<i>&lt;show share tree node&gt;</i></dt> 
<dd>Shows the name and shares of the specified share tree node(s) (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). The <i>node_path</i> is a hierarchical path ([<b>/</b>]<i>node_name</i>[{<b>/</b>|<b>.</b>}<i>node_name</i>...]) specifying the location of a node in the share tree.</dd> 
<dt><b>-sstree</b>	<i>&lt;show share tree&gt;</i></dt> 
<dd>Shows the definition of the share tree (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)). A different view is provided by <b>-bonsai</b>.</dd> 
<dt><b>-sst</b>	<i>&lt;show formatted share tree&gt;</i></dt> 
<dd>Shows the definition of the share tree in a tree view (see <i><a href="/docs/linux/man/5-share_tree/">share_tree</a></i>(5)).</dd> 
<dt><b>-sss</b>	<i>&lt;show scheduler status&gt;</i></dt> 
<dd>Currently displays the host on which the Grid Engine scheduler is active or an error message if no scheduler is running.</dd> 
<dt><b>-su</b> <i>acl_name</i>	<i>&lt;show user ACL&gt;</i></dt> 
<dd>Displays a Grid Engine user access list (ACL).</dd> 
<dt><b>-sul</b>	<i>&lt;show user lists&gt;</i></dt> 
<dd>Displays a list of names of all currently defined Grid Engine user access lists (ACLs).</dd> 
<dt><b>-suser</b> <i>user</i>,...	<i>&lt;show user&gt;</i></dt> 
<dd>Shows the definition of the specified user(s) (see <i><a href="/docs/linux/man/5-user/">user</a></i>(5)).</dd> 
<dt><b>-suserl</b>	<i>&lt;show users&gt;</i></dt> 
<dd>Shows the list of all currently defined users.</dd> 
<dt><b>-tsm</b>	<i>&lt;trigger scheduler monitoring&gt;</i></dt> 
<dd>The Grid Engine scheduler is forced by this option to print trace messages of its next scheduling run to the file <i>&lt;sge_root&gt;/&lt;cell&gt;/common/schedd_runlog</i>. The messages indicate the reasons for jobs and queues not being selected in that run. Requires root or manager privileges. <p>Note, that the reasons for job requirements being invalid with respect to resource availability of queues are displayed using the format as described for the <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) <b>-F</b> option (see description of <b>Full Format</b> in section <b>OUTPUT FORMATS</b> of the <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) manual page.</p> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qconf</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry instead to define that port.</dd> 
<dt><b>SGE_EXECD_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry instead to define that port.</dd> 
<dt><b>SGE_SINGLE_LINE</b></dt> 
<dd>If set, indicates that long lines should not be broken up using backslashes. This setting is useful for scripts which expect one entry per line.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Modifications to a queue configuration do not affect an active queue, taking effect on next invocation of the queue (i.e., the next job).</p> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/5-access_list/">access_list</a></i>(5), <i><a href="/docs/linux/man/5-checkpoint/">checkpoint</a></i>(5), <i><a href="/docs/linux/man/5-complex/">complex</a></i>(5), <i><a href="/docs/linux/man/5-host_conf/">host_conf</a></i>(5), <i><a href="/docs/linux/man/5-project/">project</a></i>(5), <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1), <i><a href="/docs/linux/man/5-queue_conf/">queue_conf</a></i>(5), <i><a href="/docs/linux/man/5-sge_conf/">sge_conf</a></i>(5), <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8), <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8), <i><a href="/docs/linux/man/5-sge_resource_quota/">sge_resource_quota</a></i>(5)</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
