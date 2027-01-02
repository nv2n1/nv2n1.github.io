---
title: "sinfo(1)"
name: "sinfo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sinfo/"
description: "sinfo – View information about Slurm nodes and partitions."
---

<p>sinfo – View information about Slurm nodes and partitions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>sinfo [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sinfo</b> is used to view partition and node information for a system running Slurm.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display information about all partitions. This causes information to be displayed about partitions that are configured as hidden and partitions that are unavailable to the user's group.</dd>
</dl>
<dl> 
<dt><b>-M</b>, <b>--clusters</b>=&lt;<i>string</i>&gt;</dt> 
<dd>Clusters to issue commands to. Multiple cluster names may be comma separated. A value of '<b>all</b>' will query all clusters. Note that the <b>slurmdbd</b> must be up for this option to work properly, unless running in a federation with either <b>FederationParameters=fed_display</b> configured or the <b>--federation</b> option set. This option implicitly sets the <b>--local</b> option.</dd>
</dl>
<dl> 
<dt><b>-d</b>, <b>--dead</b></dt> 
<dd>Only show nodes that have unexpectedly stopped responding. This may not show nodes in a POWERED_DOWN state since they are expected to be down.</dd>
</dl>
<dl> 
<dt><b>-e</b>, <b>--exact</b></dt> 
<dd>If set, do not group node information on multiple nodes unless their configurations to be reported are identical. Otherwise cpu count, memory size, and disk space for nodes will be listed with the minimum value followed by a &quot;+&quot; for nodes with the same partition and state (e.g. &quot;250+&quot;).</dd>
</dl>
<dl> 
<dt><b>--federation</b></dt> 
<dd>Show all partitions from the federation if a member of one.</dd>
</dl>
<dl> 
<dt><b>-F</b>, <b>--future</b></dt> 
<dd>Report nodes in FUTURE state.</dd>
</dl>
<dl> 
<dt><b>-o</b>, <b>--format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Specify the information to be displayed using an <b>sinfo</b> format string. If the command is executed in a federated cluster environment and information about more than one cluster is to be displayed and the <b>-h, --noheader</b> option is used, then the cluster name will be displayed before the default output formats shown below. Format strings transparently used by <b>sinfo</b> when running with various options are:</dd>
</dl> <dl> 
<dt><i>default</i></dt> 
<dd>&quot;%#P %.5a %.10l %.6D %.6t %N&quot;</dd>
</dl>
<dl> 
<dt><i>--summarize</i></dt> 
<dd>&quot;%#P %.5a %.10l %.16F %N&quot;</dd>
</dl>
<dl> 
<dt><i>--long</i></dt> 
<dd>&quot;%#P %.5a %.10l %.10s %.4r %.8h %.10g %.6D %.11T %.11i %N&quot;</dd>
</dl>
<dl> 
<dt><i>--Node</i></dt> 
<dd>&quot;%#N %.6D %#P %6t&quot;</dd>
</dl>
<dl> 
<dt><i>--long --Node</i></dt> 
<dd>&quot;%#N %.6D %#P %.11T %.4c %.8z %.6m %.8d %.6w %.8f %20E&quot;</dd>
</dl>
<dl> 
<dt><i>--list-reasons</i></dt> 
<dd>&quot;%20E %9u %19H %N&quot;</dd>
</dl>
<dl> 
<dt><i>--long --list-reasons</i></dt> 
<dd>&quot;%20E %12U %19H %6t %N&quot;</dd>
<dd> <p>In the above format strings, the use of &quot;#&quot; represents the maximum length of any partition name or node list to be printed. A pass is made over the records to be printed to establish the size in order to align the sinfo output, then a second pass is made over the records to print them. Note that the literal character &quot;#&quot; itself is not a valid field length specification, but is only used to document this behavior.</p> <p>The format of each field is &quot;%[[.]size]type[suffix]&quot;</p> </dd></dl> <dl> 
<dt><i>size</i></dt> 
<dd>Minimum field size. If no size is specified, whatever is needed to print the information will be used.</dd>
</dl>
<dl> 
<dt><i>.</i></dt> 
<dd>Indicates the output should be right justified and size must be specified. By default output is left justified.</dd>
</dl>
<dl> 
<dt><i>suffix</i></dt> 
<dd>Arbitrary string to append to the end of the field.</dd>
</dl> <p>Valid <i>type</i> specifications include:</p> <dl> 
<dt><b>%all</b></dt> 
<dd>Print all fields available for this data type with a vertical bar separating each field.</dd>
</dl>
<dl> 
<dt><b>%a</b></dt> 
<dd>State/availability of a partition.</dd>
</dl>
<dl> 
<dt><b>%A</b></dt> 
<dd>Number of nodes by state in the format &quot;allocated/idle&quot;. Do not use this with a node state option (&quot;%t&quot; or &quot;%T&quot;) or the different node states will be placed on separate lines.</dd>
</dl>
<dl> 
<dt><b>%b</b></dt> 
<dd>Features currently active on the nodes, also see <b>%f</b>.</dd>
</dl>
<dl> 
<dt><b>%B</b></dt> 
<dd>The max number of CPUs per node available to jobs in the partition.</dd>
</dl>
<dl> 
<dt><b>%c</b></dt> 
<dd>Number of CPUs per node.</dd>
</dl>
<dl> 
<dt><b>%C</b></dt> 
<dd>Number of CPUs by state in the format &quot;allocated/idle/other/total&quot;. Do not use this with a node state option (&quot;%t&quot; or &quot;%T&quot;) or the different node states will be placed on separate lines.</dd>
</dl>
<dl> 
<dt><b>%d</b></dt> 
<dd>Size of temporary disk space per node in mebibytes.</dd>
</dl>
<dl> 
<dt><b>%D</b></dt> 
<dd>Number of nodes.</dd>
</dl>
<dl> 
<dt><b>%e</b></dt> 
<dd>The total memory, in MiB, currently free on the node as reported by the OS. This value is for informational use only and is not used for scheduling.</dd>
</dl>
<dl> 
<dt><b>%E</b></dt> 
<dd>The reason a node is unavailable (down, drained, or draining states).</dd>
</dl>
<dl> 
<dt><b>%f</b></dt> 
<dd>Features available the nodes, also see <b>%b</b>.</dd>
</dl>
<dl> 
<dt><b>%F</b></dt> 
<dd>Number of nodes by state in the format &quot;allocated/idle/other/total&quot;. Note the use of this format option with a node state format option (&quot;%t&quot; or &quot;%T&quot;) will result in the different node states being be reported on separate lines.</dd>
</dl>
<dl> 
<dt><b>%g</b></dt> 
<dd>Groups which may use the nodes.</dd>
</dl>
<dl> 
<dt><b>%G</b></dt> 
<dd>Generic resources (gres) associated with the nodes.</dd>
</dl>
<dl> 
<dt><b>%h</b></dt> 
<dd>Print the OverSubscribe setting for the partition.</dd>
</dl>
<dl> 
<dt><b>%H</b></dt> 
<dd>Print the timestamp of the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>%i</b></dt> 
<dd>If a node is in an advanced reservation print the name of that reservation.</dd>
</dl>
<dl> 
<dt><b>%I</b></dt> 
<dd>Partition job priority weighting factor.</dd>
</dl>
<dl> 
<dt><b>%l</b></dt> 
<dd>Maximum time for any job in the format &quot;days-hours:minutes:seconds&quot;</dd>
</dl>
<dl> 
<dt><b>%L</b></dt> 
<dd>Default time for any job in the format &quot;days-hours:minutes:seconds&quot;</dd>
</dl>
<dl> 
<dt><b>%m</b></dt> 
<dd>Size of memory per node in mebibytes.</dd>
</dl>
<dl> 
<dt><b>%M</b></dt> 
<dd>PreemptionMode.</dd>
</dl>
<dl> 
<dt><b>%n</b></dt> 
<dd>List of node hostnames.</dd>
</dl>
<dl> 
<dt><b>%N</b></dt> 
<dd>List of node names.</dd>
</dl>
<dl> 
<dt><b>%o</b></dt> 
<dd>List of node communication addresses.</dd>
</dl>
<dl> 
<dt><b>%O</b></dt> 
<dd>CPU load of a node as reported by the OS.</dd>
</dl>
<dl> 
<dt><b>%p</b></dt> 
<dd>Partition scheduling tier priority.</dd>
</dl>
<dl> 
<dt><b>%P</b></dt> 
<dd>Partition name followed by &quot;*&quot; for the default partition, also see <b>%R</b>.</dd>
</dl>
<dl> 
<dt><b>%r</b></dt> 
<dd>Only user root may initiate jobs, &quot;yes&quot; or &quot;no&quot;.</dd>
</dl>
<dl> 
<dt><b>%R</b></dt> 
<dd>Partition name, also see <b>%P</b>.</dd>
</dl>
<dl> 
<dt><b>%s</b></dt> 
<dd>Maximum job size in nodes.</dd>
</dl>
<dl> 
<dt><b>%S</b></dt> 
<dd>Allowed allocating nodes.</dd>
</dl>
<dl> 
<dt><b>%t</b></dt> 
<dd>State of nodes, compact form.</dd>
</dl>
<dl> 
<dt><b>%T</b></dt> 
<dd>State of nodes, extended form.</dd>
</dl>
<dl> 
<dt><b>%u</b></dt> 
<dd>Print the user name of who set the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>%U</b></dt> 
<dd>Print the user name and uid of who set the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>%v</b></dt> 
<dd>Print the running slurmd version. If reporting on a node list, print the version of the first node in the list.</dd>
</dl>
<dl> 
<dt><b>%V</b></dt> 
<dd>Print the cluster name if running in a federation.</dd>
</dl>
<dl> 
<dt><b>%w</b></dt> 
<dd>Scheduling weight of the nodes.</dd>
</dl>
<dl> 
<dt><b>%X</b></dt> 
<dd>Number of sockets per node.</dd>
</dl>
<dl> 
<dt><b>%Y</b></dt> 
<dd>Number of cores per socket.</dd>
</dl>
<dl> 
<dt><b>%Z</b></dt> 
<dd>Number of threads per core.</dd>
</dl>
<dl> 
<dt><b>%z</b></dt> 
<dd>Extended processor information: number of sockets, cores, threads (S:C:T) per node.</dd>
</dl>
<dl> 
<dt><b>-O</b>, <b>--Format</b>=&lt;<i>output_format</i>&gt;</dt> 
<dd>Specify the information to be displayed. Also see the <b>-o &lt;output_format&gt;</b>, <b>--format=&lt;output_format&gt;</b> option (which supports greater flexibility in formatting, but does not support access to all fields because we ran out of letters). Requests a comma separated list of job information to be displayed. <p>The format of each field is &quot;type[:[.][size][suffix]]&quot;</p> </dd>
</dl> <dl> 
<dt><i>size</i></dt> 
<dd>The maximum field size. If no size is specified, 20 characters will be allocated to print the information.</dd>
</dl>
<dl> 
<dt><i>.</i></dt> 
<dd>Indicates the output should be right justified and size must be specified. By default, output is left justified.</dd>
</dl>
<dl> 
<dt><i>suffix</i></dt> 
<dd>Arbitrary string to append to the end of the field.</dd>
</dl> <p>Valid <i>type</i> specifications include:</p> <dl> 
<dt><b>All</b></dt> 
<dd>Print all fields available in the -o format for this data type with a vertical bar separating each field.</dd>
</dl>
<dl> 
<dt><b>AllocMem</b></dt> 
<dd>Prints the amount of allocated memory on a node.</dd>
</dl>
<dl> 
<dt><b>AllocNodes</b></dt> 
<dd>Allowed allocating nodes.</dd>
</dl>
<dl> 
<dt><b>Available</b></dt> 
<dd>State/availability of a partition.</dd>
</dl>
<dl> 
<dt><b>Cluster</b></dt> 
<dd>Print the cluster name if running in a federation.</dd>
</dl>
<dl> 
<dt><b>Comment</b></dt> 
<dd>Comment. (Arbitrary descriptive string)</dd>
</dl>
<dl> 
<dt><b>Cores</b></dt> 
<dd>Number of cores per socket.</dd>
</dl>
<dl> 
<dt><b>CPUs</b></dt> 
<dd>Number of CPUs per node.</dd>
</dl>
<dl> 
<dt><b>CPUsLoad</b></dt> 
<dd>CPU load of a node as reported by the OS.</dd>
</dl>
<dl> 
<dt><b>CPUsState</b></dt> 
<dd>Number of CPUs by state in the format &quot;allocated/idle/other/total&quot;. Do not use this with a node state option (&quot;%t&quot; or &quot;%T&quot;) or the different node states will be placed on separate lines.</dd>
</dl>
<dl> 
<dt><b>DefaultTime</b></dt> 
<dd>Default time for any job in the format &quot;days-hours:minutes:seconds&quot;.</dd>
</dl>
<dl> 
<dt><b>Disk</b></dt> 
<dd>Size of temporary disk space per node in mebibytes.</dd>
</dl>
<dl> 
<dt><b>Extra</b></dt> 
<dd>Arbitrary string on the node.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 
<dd>Features available on the nodes. Also see <b>features_act</b>.</dd>
</dl>
<dl> 
<dt><b>features_act</b></dt> 
<dd>Features currently active on the nodes. Also see <b>features</b>.</dd>
</dl>
<dl> 
<dt><b>FreeMem</b></dt> 
<dd>The total memory, in MiB, currently free on the node as reported by the OS. This value is for informational use only and is not used for scheduling.</dd>
</dl>
<dl> 
<dt><b>Gres</b></dt> 
<dd>Generic resources (gres) associated with the nodes.</dd>
</dl>
<dl> 
<dt><b>GresUsed</b></dt> 
<dd>Generic resources (gres) currently in use on the nodes. For shared GRES usage details, see <i>https://slurm.schedmd.com/gres.html#Shared_GRES_Usage</i>.</dd>
</dl>
<dl> 
<dt><b>Groups</b></dt> 
<dd>Groups which may use the nodes.</dd>
</dl>
<dl> 
<dt><b>MaxCPUsPerNode</b></dt> 
<dd>The max number of CPUs per node available to jobs in the partition.</dd>
</dl>
<dl> 
<dt><b>Memory</b></dt> 
<dd>Size of memory per node in mebibytes.</dd>
</dl>
<dl> 
<dt><b>NodeAddr</b></dt> 
<dd>List of node communication addresses.</dd>
</dl>
<dl> 
<dt><b>NodeAI</b></dt> 
<dd>Number of nodes by state in the format &quot;allocated/idle&quot;. Do not use this with a node state option (&quot;%t&quot; or &quot;%T&quot;) or the different node states will be placed on separate lines.</dd>
</dl>
<dl> 
<dt><b>NodeAIOT</b></dt> 
<dd>Number of nodes by state in the format &quot;allocated/idle/other/total&quot;. Do not use this with a node state option (&quot;%t&quot; or &quot;%T&quot;) or the different node states will be placed on separate lines.</dd>
</dl>
<dl> 
<dt><b>NodeHost</b></dt> 
<dd>List of node hostnames.</dd>
</dl>
<dl> 
<dt><b>NodeList</b></dt> 
<dd>List of node names.</dd>
</dl>
<dl> 
<dt><b>Nodes</b></dt> 
<dd>Number of nodes.</dd>
</dl>
<dl> 
<dt><b>OverSubscribe</b></dt> 
<dd>Whether jobs may oversubscribe compute resources (e.g. CPUs).</dd>
</dl>
<dl> 
<dt><b>Partition</b></dt> 
<dd>Partition name followed by &quot;*&quot; for the default partition, also see <b>%R</b>.</dd>
</dl>
<dl> 
<dt><b>PartitionName</b></dt> 
<dd>Partition name, also see <b>%P</b>.</dd>
</dl>
<dl> 
<dt><b>Port</b></dt> 
<dd>Node TCP port.</dd>
</dl>
<dl> 
<dt><b>PreemptMode</b></dt> 
<dd>Preemption mode.</dd>
</dl>
<dl> 
<dt><b>PriorityJobFactor</b></dt> 
<dd>Partition factor used by priority/multifactor plugin in calculating job priority.</dd>
</dl>
<dl> 
<dt><b>PriorityTier</b> or <b>Priority</b></dt> 
<dd>Partition scheduling tier priority.</dd>
</dl>
<dl> 
<dt><b>Reason</b></dt> 
<dd>The reason a node is unavailable (down, drained, or draining states).</dd>
</dl>
<dl> 
<dt><b>Root</b></dt> 
<dd>Only user root may initiate jobs, &quot;yes&quot; or &quot;no&quot;.</dd>
</dl>
<dl> 
<dt><b>Size</b></dt> 
<dd>Maximum job size in nodes.</dd>
</dl>
<dl> 
<dt><b>SocketCoreThread</b></dt> 
<dd>Extended processor information: number of sockets, cores, threads (S:C:T) per node.</dd>
</dl>
<dl> 
<dt><b>Sockets</b></dt> 
<dd>Number of sockets per node.</dd>
</dl>
<dl> 
<dt><b>StateCompact</b></dt> 
<dd>State of nodes, compact form.</dd>
</dl>
<dl> 
<dt><b>StateLong</b></dt> 
<dd>State of nodes, extended form.</dd>
</dl>
<dl> 
<dt><b>StateComplete</b></dt> 
<dd>State of nodes, including all node state flags. e.g. &quot;idle+cloud+power&quot;</dd>
</dl>
<dl> 
<dt><b>Threads</b></dt> 
<dd>Number of threads per core.</dd>
</dl>
<dl> 
<dt><b>Time</b></dt> 
<dd>Maximum time for any job in the format &quot;days-hours:minutes:seconds&quot;.</dd>
</dl>
<dl> 
<dt><b>TimeStamp</b></dt> 
<dd>Print the timestamp of the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>User</b></dt> 
<dd>Print the user name of who set the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>UserLong</b></dt> 
<dd>Print the user name and uid of who set the reason a node is unavailable.</dd>
</dl>
<dl> 
<dt><b>Version</b></dt> 
<dd>Print the running slurmd version. If reporting on a node list, print the version of the first node in the list.</dd>
</dl>
<dl> 
<dt><b>Weight</b></dt> 
<dd>Scheduling weight of the nodes.</dd>
</dl>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a message describing all <b>sinfo</b> options.</dd>
</dl>
<dl> 
<dt><b>--hide</b></dt> 
<dd>Do not display information about hidden partitions. Partitions that are configured as hidden or are not available to the user's group will not be displayed. This is the default behavior.</dd>
</dl>
<dl> 
<dt><b>-i</b>, <b>--iterate</b>=&lt;<i>seconds</i>&gt;</dt> 
<dd>Print the state on a periodic basis. Sleep for the indicated number of seconds between reports. By default prints a time stamp with the header.</dd>
</dl>
<dl> 
<dt><b>--json</b>, <b>--json</b>=<i>list</i>, <b>--json</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as JSON using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used.</dd>
</dl>
<dl> 
<dt><b>-R</b>, <b>--list-reasons</b></dt> 
<dd>List reasons nodes are in the down, drained, fail or failing state. When nodes are in these states Slurm supports the inclusion of a &quot;reason&quot; string by an administrator. This option will display the first 20 characters of the reason field and list of nodes with that reason for all nodes that are, by default, down, drained, draining or failing. This option may be used with other node filtering options (e.g. <b>-r</b>, <b>-d</b>, <b>-t</b>, <b>-n</b>), however, combinations of these options that result in a list of nodes that are not down or drained or failing will not produce any output. When used with <b>-l</b> the output additionally includes the current node state.</dd>
</dl>
<dl> 
<dt><b>--local</b></dt> 
<dd>Show only jobs local to this cluster. Ignore other clusters in this federation (if any). Overrides <b>--federation</b>.</dd>
</dl>
<dl> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Print more detailed information. This is ignored if the <b>--format</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>--noconvert</b></dt> 
<dd>Don't convert units from their original type (e.g. 2048M won't be converted to 2G).</dd>
</dl>
<dl> 
<dt><b>-N</b>, <b>--Node</b></dt> 
<dd>Print information in a node-oriented format with one line per node and partition. That is, if a node belongs to more than one partition, then one line for each node-partition pair will be shown. If <b>--partition</b> is also specified, then only one line per node in this partition is shown. The default is to print information in a partition-oriented format. This is ignored if the <b>--format</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>-n</b>, <b>--nodes</b>=&lt;<i>nodes</i>&gt;</dt> 
<dd>Print information about the specified node(s). Multiple nodes may be comma separated or expressed using a node range expression (e.g. &quot;linux[00-17]&quot;) Limiting the query to just the relevant nodes can measurably improve the performance of the command for large clusters.</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--noheader</b></dt> 
<dd>Do not print a header on the output.</dd>
</dl>
<dl> 
<dt><b>-p</b>, <b>--partition</b>=&lt;<i>partition</i>&gt;</dt> 
<dd>Print information about the node(s) in the specified partition(s). Multiple partitions are separated by commas.</dd>
</dl>
<dl> 
<dt><b>-T</b>, <b>--reservation</b></dt> 
<dd>Only display information about Slurm reservations. <p><b>NOTE</b>: This option causes <b>sinfo</b> to ignore most other options, which are focused on partition and node information.</p> </dd>
</dl>
<dl> 
<dt><b>-r</b>, <b>--responding</b></dt> 
<dd>Exclude any nodes that have unexpectedly stopped responding. This is the opposite of <b>--dead</b>.</dd>
</dl>
<dl> 
<dt><b>-S</b>, <b>--sort</b>=&lt;<i>sort_list</i>&gt;</dt> 
<dd>Specification of the order in which records should be reported. This uses the same field specification as the &lt;output_format&gt;. Multiple sorts may be performed by listing multiple sort fields separated by commas. The field specifications may be preceded by &quot;+&quot; or &quot;-&quot; for ascending (default) and descending order respectively. The partition field specification, &quot;P&quot;, may be preceded by a &quot;#&quot; to report partitions in the same order that they appear in Slurm's configuration file, <b>slurm.conf</b>. For example, a sort value of &quot;+P,-m&quot; requests that records be printed in order of increasing partition name and within a partition by decreasing memory size. The default value of sort is &quot;#P,-t&quot; (partitions ordered as configured then decreasing node state). If the <b>--Node</b> option is selected, the default sort value is &quot;N&quot; (increasing node name).</dd>
</dl>
<dl> 
<dt><b>-t</b>, <b>--states</b>=&lt;<i>states</i>&gt;</dt> 
<dd>List nodes only having the given state(s). Multiple states may be comma separated and the comparison is case insensitive. If the states are separated by '+', then the nodes must be in all states. The state can be prefixed with '~' which will invert the result of match. Possible values include (case insensitive): ALLOC, ALLOCATED, BLOCKED, CLOUD, COMP, COMPLETING, DOWN, DRAIN (for node in DRAINING or DRAINED states), DRAINED, DRAINING, FAIL, FUTURE, FUTR, IDLE, MAINT, MIX, MIXED, NO_RESPOND, PLANNED, POWER_DOWN, POWERING_DOWN, POWERED_DOWN, POWERING_UP, REBOOT_ISSUED, REBOOT_REQUESTED, RESV, RESERVED, UNK, and UNKNOWN. By default nodes in the specified state are reported whether they are responding or not. The <b>--dead</b> and <b>--responding</b> options may be used to filter nodes by the corresponding flag.</dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--summarize</b></dt> 
<dd>List only a partition state summary with no node state details. This is ignored if the <b>--format</b> option is specified.</dd>
</dl>
<dl> 
<dt><b>--usage</b></dt> 
<dd>Print a brief message listing the <b>sinfo</b> options.</dd>
</dl>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Provide detailed event logging through program execution.</dd>
</dl>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd>
</dl>
<dl> 
<dt><b>--yaml</b>, <b>--yaml</b>=<i>list</i>, <b>--yaml</b>=&lt;<i>data_parser</i>&gt;</dt> 
<dd>Dump information as YAML using the default data_parser plugin or explicit data_parser with parameters. All information is dumped, even if it would normally not be. Sorting and formatting arguments passed to other options are ignored; however, most filtering arguments are still used.</dd>
</dl> <h2>OUTPUT FIELD DESCRIPTIONS</h2>
<dl> 
<dt><b>AVAIL</b></dt> 
<dd>Partition state. Can be either <b>up</b>, <b>down</b>, <b>drain</b>, or <b>inact</b> (for INACTIVE). See the partition definition's <b>State</b> parameter in the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>CPUS</b></dt> 
<dd>Count of CPUs (processors) on these nodes.</dd>
</dl>
<dl> 
<dt><b>S:C:T</b></dt> 
<dd>Count of sockets (S), cores (C), and threads (T) on these nodes.</dd>
</dl>
<dl> 
<dt><b>SOCKETS</b></dt> 
<dd>Count of sockets on these nodes.</dd>
</dl>
<dl> 
<dt><b>CORES</b></dt> 
<dd>Count of cores on these nodes.</dd>
</dl>
<dl> 
<dt><b>THREADS</b></dt> 
<dd>Count of threads on these nodes.</dd>
</dl>
<dl> 
<dt><b>GROUPS</b></dt> 
<dd>Resource allocations in this partition are restricted to the named groups. <b>all</b> indicates that all groups may use this partition.</dd>
</dl>
<dl> 
<dt><b>JOB_SIZE</b></dt> 
<dd>Minimum and maximum node count that can be allocated to any user job. A single number indicates the minimum and maximum node count are the same. <b>infinite</b> is used to identify partitions without a maximum node count.</dd>
</dl>
<dl> 
<dt><b>TIMELIMIT</b></dt> 
<dd>Maximum time limit for any user job in days-hours:minutes:seconds. <b>infinite</b> is used to identify partitions without a job time limit.</dd>
</dl>
<dl> 
<dt><b>MEMORY</b></dt> 
<dd>Size of real memory in mebibytes on these nodes.</dd>
</dl>
<dl> 
<dt><b>NODELIST</b></dt> 
<dd>Names of nodes associated with this particular configuration.</dd>
</dl>
<dl> 
<dt><b>NODES</b></dt> 
<dd>Count of nodes with this particular configuration.</dd>
</dl>
<dl> 
<dt><b>NODES(A/I)</b></dt> 
<dd>Count of nodes with this particular configuration by node state in the form &quot;allocated/idle&quot;.</dd>
</dl>
<dl> 
<dt><b>NODES(A/I/O/T)</b></dt> 
<dd>Count of nodes with this particular configuration by node state in the form &quot;allocated/idle/other/total&quot;.</dd>
</dl>
<dl> 
<dt><b>PARTITION</b></dt> 
<dd>Name of a partition. Note that the suffix &quot;*&quot; identifies the default partition.</dd>
</dl>
<dl> 
<dt><b>PORT</b></dt> 
<dd>Local TCP port used by slurmd on the node.</dd>
</dl>
<dl> 
<dt><b>ROOT</b></dt> 
<dd>Is the ability to allocate resources in this partition restricted to user root, <b>yes</b> or <b>no</b>.</dd>
</dl>
<dl> 
<dt><b>OVERSUBSCRIBE</b></dt> 
<dd>Whether the partition allows more than one job at a time on the same resource (node, socket, or core per <b>SelectTypeParameters</b>), and the maximum share when applicable.</dd>
</dl> <dl> 
<dt><b>NO</b>: no sharing, only one job per resource.</dt> 
 
<dt><b>YES:n</b>: sharing allowed when the job requests <b>--oversubscribe</b>,</dt> 
<dd>up to <b>n</b> jobs per resource.</dd> 
<dt><b>FORCE:n</b>: sharing always allowed, up to <b>n</b> jobs per resource (jobs</dt> 
<dd>cannot opt out).</dd>
</dl> 
<dl> 
<dt><b>STATE</b></dt> 
<dd>State of the nodes. Possible states include: allocated, blocked, completing, down, drained, draining, fail, failing, future, idle, maint, mixed, planned, power_down, power_up, reserved, and unknown. Their abbreviated forms are: alloc, block, comp, down, drain, drng, fail, failg, futr, idle, maint, mix, plnd, pow_dn, pow_up, resv, and unk respectively. <p><b>NOTE</b>: The suffix &quot;*&quot; identifies nodes that are presently not responding.</p> </dd>
</dl>
<dl> 
<dt><b>TMP_DISK</b></dt> 
<dd>Size of temporary disk space in mebibytes on these nodes.</dd>
</dl> <h2>NODE STATE CODES</h2>
<p>Node state codes are shortened as required for the field size. These node states may be followed by a special character to identify state flags associated with the node. The following node suffixes and states are used:</p>

<dl> 
<dt><b>*</b></dt> 
<dd>The node is presently not responding and will not be allocated any new work. If the node remains non-responsive, it will be placed in the <b>DOWN</b> state (except in the case of <b>COMPLETING</b>, <b>DRAINED</b>, <b>DRAINING</b>, <b>FAIL</b>, <b>FAILING</b> nodes).</dd>
</dl>
<dl> 
<dt><b>~</b></dt> 
<dd>The node is presently in powered off.</dd>
</dl>
<dl> 
<dt><b>#</b></dt> 
<dd>The node is presently being powered up or configured.</dd>
</dl>
<dl> 
<dt><b>!</b></dt> 
<dd>The node is pending power down.</dd>
</dl>
<dl> 
<dt><b>%</b></dt> 
<dd>The node is presently being powered down.</dd>
</dl>
<dl> 
<dt><b>$</b></dt> 
<dd>The node is currently in a reservation with a flag value of &quot;maintenance&quot;.</dd>
</dl>
<dl> 
<dt><b>@</b></dt> 
<dd>The node is pending reboot.</dd>
</dl>
<dl> 
<dt><b>^</b></dt> 
<dd>The node reboot was issued.</dd>
</dl>
<dl> 
<dt><b>-</b></dt> 
<dd>The node is planned by the backfill scheduler for a higher priority job.</dd>
</dl>
<dl> 
<dt><b>ALLOCATED</b></dt> 
<dd>The node has been allocated to one or more jobs.</dd>
</dl>
<dl> 
<dt><b>ALLOCATED+</b></dt> 
<dd>The node is allocated to one or more active jobs plus one or more jobs are in the process of COMPLETING.</dd>
</dl>
<dl> 
<dt><b>BLOCKED</b></dt> 
<dd>The node has been blocked by exclusive topo job.</dd>
</dl>
<dl> 
<dt><b>COMPLETING</b></dt> 
<dd>All jobs associated with this node are in the process of COMPLETING. This node state will be removed when all of the job's processes have terminated and the Slurm epilog program (if any) has terminated. While a node is in the COMPLETING state, it is not eligible for new job placement and no jobs will be scheduled on it. See the <b>Epilog</b> parameter description in the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>DOWN</b></dt> 
<dd>The node is unavailable for use. Slurm can automatically place nodes in this state if some failure occurs. System administrators may also explicitly place nodes in this state. If a node resumes normal operation, Slurm can automatically return it to service. See the <b>ReturnToService</b> and <b>SlurmdTimeout</b> parameter descriptions in the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>DRAINED</b></dt> 
<dd>The node is unavailable for use per system administrator request. See the <b>update node</b> command in the <b>scontrol</b>(1) man page or the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>DRAINING</b></dt> 
<dd>The node is currently allocated a job, but will not be allocated additional jobs. The node state will be changed to state <b>DRAINED</b> when the last job on it completes. Nodes enter this state per system administrator request. See the <b>update</b> <b>node</b> command in the <b>scontrol</b>(1) man page or the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>FAIL</b></dt> 
<dd>The node is expected to fail soon and is unavailable for use per system administrator request. See the <b>update node</b> command in the <b>scontrol</b>(1) man page or the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>FAILING</b></dt> 
<dd>The node is currently executing a job, but is expected to fail soon and is unavailable for use per system administrator request. See the <b>update node</b> command in the <b>scontrol</b>(1) man page or the <b>slurm.conf</b>(5) man page for more information.</dd>
</dl>
<dl> 
<dt><b>FUTURE</b></dt> 
<dd>The node is currently not fully configured, but expected to be available at some point in the indefinite future for use.</dd>
</dl>
<dl> 
<dt><b>IDLE</b></dt> 
<dd>The node is not allocated to any jobs and is available for use.</dd>
</dl>
<dl> 
<dt><b>INVAL</b></dt> 
<dd>The node did not register correctly with the controller. This happens when a node registers with less resources than configured in the slurm.conf file. The node will clear from this state with a valid registration (i.e. a slurmd restart is required).</dd>
</dl>
<dl> 
<dt><b>MAINT</b></dt> 
<dd>The node is currently in a reservation with a flag value of &quot;maintenance&quot;.</dd>
</dl>
<dl> 
<dt><b>REBOOT_ISSUED</b></dt> 
<dd>A reboot request has been sent to the agent configured to handle this request.</dd>
</dl>
<dl> 
<dt><b>REBOOT_REQUESTED</b></dt> 
<dd>A request to reboot this node has been made, but hasn't been handled yet.</dd>
</dl>
<dl> 
<dt><b>MIXED</b></dt> 
<dd>The node has some of its CPUs <b>ALLOCATED</b> while others are <b>IDLE</b>. Or the node has a suspended job allocated to some of its TRES (e.g. memory).</dd>
</dl>
<dl> 
<dt><b>PLANNED</b></dt> 
<dd>The node is planned by the backfill scheduler for a higher priority job.</dd>
</dl>
<dl> 
<dt><b>POWER_DOWN</b></dt> 
<dd>The node is pending power down.</dd>
</dl>
<dl> 
<dt><b>POWERED_DOWN</b></dt> 
<dd>The node is currently powered down and not capable of running any jobs.</dd>
</dl>
<dl> 
<dt><b>POWERING_DOWN</b></dt> 
<dd>The node is in the process of powering down and not capable of running any jobs.</dd>
</dl>
<dl> 
<dt><b>POWERING_UP</b></dt> 
<dd>The node is in the process of being powered up.</dd>
</dl>
<dl> 
<dt><b>RESERVED</b></dt> 
<dd>The node is in an advanced reservation and not generally available.</dd>
</dl>
<dl> 
<dt><b>UNKNOWN</b></dt> 
<dd>The Slurm controller has just started and the node's state has not yet been determined.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Executing <b>sinfo</b> sends a remote procedure call to <b>slurmctld</b>. If enough calls from <b>sinfo</b> or other Slurm client commands that send remote procedure calls to the <b>slurmctld</b> daemon come in at once, it can result in a degradation of performance of the <b>slurmctld</b> daemon, possibly resulting in a denial of service.</p>
<p>Do not run <b>sinfo</b> or other Slurm client commands that send remote procedure calls to <b>slurmctld</b> from loops in shell scripts or other programs. Ensure that programs limit calls to <b>sinfo</b> to the minimum necessary for the information you are trying to gather.</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<p>Some <b>sinfo</b> options may be set via environment variables. These environment variables, along with their corresponding options, are listed below. <b>NOTE</b>: Command line options will always override these settings.</p>

<dl> 
<dt><b>SINFO_ALL</b></dt> 
<dd>Same as <b>-a, --all</b></dd>
</dl>
<dl> 
<dt><b>SINFO_FEDERATION</b></dt> 
<dd>Same as <b>--federation</b></dd>
</dl>
<dl> 
<dt><b>SCONTROL_FUTURE</b></dt> 
<dd><b>-F, --future</b></dd>
</dl>
<dl> 
<dt><b>SINFO_FORMAT</b></dt> 
<dd>Same as <b>-o &lt;output_format&gt;, --format=&lt;output_format&gt;</b></dd>
</dl>
<dl> 
<dt><b>SINFO_LOCAL</b></dt> 
<dd>Same as <b>--local</b></dd>
</dl>
<dl> 
<dt><b>SINFO_PARTITION</b></dt> 
<dd>Same as <b>-p &lt;partition&gt;, --partition=&lt;partition&gt;</b></dd>
</dl>
<dl> 
<dt><b>SINFO_SORT</b></dt> 
<dd>Same as <b>-S &lt;sort&gt;, --sort=&lt;sort&gt;</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CLUSTERS</b></dt> 
<dd>Same as <b>--clusters</b></dd>
</dl>
<dl> 
<dt><b>SLURM_CONF</b></dt> 
<dd>The location of the Slurm configuration file.</dd>
</dl>
<dl> 
<dt><b>SLURM_DEBUG_FLAGS</b></dt> 
<dd>Specify debug flags for sinfo to use. See DebugFlags in the <b>slurm.conf</b>(5) man page for a full list of flags. The environment variable takes precedence over the setting in the slurm.conf.</dd>
</dl>
<dl> 
<dt><b>SLURM_JSON</b></dt> 
<dd>Control JSON serialization:</dd>
</dl> <dl> 
<dt><b>compact</b></dt> 
<dd>Output JSON as compact as possible.</dd>
</dl>
<dl> 
<dt><b>pretty</b></dt> 
<dd>Output JSON in pretty format to make it more readable.</dd>
</dl> 
<dl> 
<dt><b>SLURM_TIME_FORMAT</b></dt> 
<dd>Specify the format used to report time stamps. A value of <i>standard</i>, the default value, generates output in the form &quot;year-month-dateThour:minute:second&quot;. A value of <i>relative</i> returns only &quot;hour:minute:second&quot; if the current day. For other dates in the current year it prints the &quot;hour:minute&quot; preceded by &quot;Tomorr&quot; (tomorrow), &quot;Ystday&quot; (yesterday), the name of the day for the coming week (e.g. &quot;Mon&quot;, &quot;Tue&quot;, etc.), otherwise the date (e.g. &quot;25 Apr&quot;). For other years it returns a date month and year without a time (e.g. &quot;6 Jun 2012&quot;). All of the time stamps use a 24 hour format. <p>A valid strftime() format can also be specified. For example, a value of &quot;%a %T&quot; will report the day of the week and a time stamp (e.g. &quot;Mon 12:34:56&quot;).</p> </dd>
</dl>
<dl> 
<dt><b>SLURM_YAML</b></dt> 
<dd>Control YAML serialization:</dd>
</dl> <dl> 
<dt><b>compact</b> Output YAML as compact as possible.</dt> 

</dl>
<dl> 
<dt><b>pretty</b> Output YAML in pretty format to make it more readable.</dt> 

</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Report basic node and partition configurations:</dt> 

<dd> <pre>$ sinfo
PARTITION AVAIL TIMELIMIT NODES STATE  NODELIST
batch     up     infinite     2 alloc  adev[8-9]
batch     up     infinite     6 idle   adev[10-15]
debug*    up        30:00     8 idle   adev[0-7]</pre>  </dd></dl>
<dl> 
<dt>Report partition summary information:</dt> 

<dd> <pre>$ sinfo -s
PARTITION AVAIL TIMELIMIT NODES(A/I/O/T) NODELIST
batch     up     infinite 2/6/0/8        adev[8-15]
debug*    up        30:00 0/8/0/8        adev[0-7]</pre>  </dd></dl>
<dl> 
<dt>Report more complete information about the partition debug:</dt> 

<dd> <pre>$ sinfo --long --partition=debug
PARTITION AVAIL TIMELIMIT JOB_SIZE ROOT OVERSUBS GROUPS NODES STATE NODELIST
debug*    up        30:00        8 no   no       all        8 idle  dev[0-7]</pre>  </dd></dl>
<dl> 
<dt>Report only those nodes that are in state DRAINED:</dt> 

<dd> <pre>$ sinfo --states=drained
PARTITION AVAIL NODES TIMELIMIT STATE  NODELIST
debug*    up        2     30:00 drain  adev[6-7]</pre>  </dd></dl>
<dl> 
<dt>Report node-oriented information with details and exact matches:</dt> 

<dd> <pre>$ sinfo -Nel
NODELIST    NODES PARTITION STATE  CPUS MEMORY TMP_DISK WEIGHT FEATURES REASON
adev[0-1]       2 debug*    idle      2   3448    38536     16 (null)   (null)
adev[2,4-7]     5 debug*    idle      2   3384    38536     16 (null)   (null)
adev3           1 debug*    idle      2   3394    38536     16 (null)   (null)
adev[8-9]       2 batch     allocated 2    246    82306     16 (null)   (null)
adev[10-15]     6 batch     idle      2    246    82306     16 (null)   (null)</pre>  </dd></dl>
<dl> 
<dt>Report only down, drained and draining nodes and their reason field:</dt> 

<dd> <pre>$ sinfo -R
REASON                              NODELIST
Memory errors                       dev[0,5]
Not Responding                      dev8</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2002-2007 The Regents of the University of California. Produced at Lawrence Livermore National Laboratory (cf, DISCLAIMER). <br/> Copyright (C) 2008-2009 Lawrence Livermore National Security. <br/> Copyright (C) 2010-2022 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>scontrol</b>(1), <b>squeue</b>(1), <b>slurm_load_ctl_conf</b> (3), <b>slurm_load_jobs</b> (3), <b>slurm_load_node</b> (3), <b>slurm_load_partitions</b> (3), <b>slurm_reconfigure</b> (3), <b>slurm_shutdown</b> (3), <b>slurm_update_job</b> (3), <b>slurm_update_node</b> (3), <b>slurm_update_partition</b> (3), <b>slurm.conf</b>(5)</p>
