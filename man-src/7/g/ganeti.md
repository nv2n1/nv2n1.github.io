---
title: "ganeti(7)"
name: "ganeti"
section: "7"
letter: "g"
url: "/docs/linux/man/7-ganeti/"
description: "ganeti – cluster-based virtualization management"
---

<p>ganeti - cluster-based virtualization management</p> <h2>Synopsis</h2>
<dl> 
 
<dd> <pre># gnt-cluster init cluster1.example.com
# gnt-node add node2.example.com
# gnt-instance add -n node2.example.com \
&gt; -o debootstrap --disk 0:size=30g \
&gt; -t plain instance1.example.com
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Ganeti software manages physical nodes and virtual instances of a cluster based on a virtualization software. The current version (2.3) supports Xen 3.x and KVM (72 or above) as hypervisors, and LXC as an experimental hypervisor.</p> <h2>Quick start</h2>
<p>First you must install the software on all the cluster nodes, either from sources or (if available) from a package. The next step is to create the initial cluster configuration, using <b>gnt-cluster init</b>.</p>
<p>Then you can add other nodes, or start creating instances.</p> <h2>Cluster architecture</h2>
<p>In Ganeti 2.0, the architecture of the cluster is a little more complicated than in 1.2. The cluster is coordinated by a master daemon (<b>ganeti-masterd</b>(8)), running on the master node. Each node runs (as before) a node daemon, and the master has the RAPI daemon running too.</p> <h3>Node roles</h3>
<p>Each node can be in one of the following states:</p>
<dl> 
<dt>master</dt> 
<dd>Only one node per cluster can be in this role, and this node is the one holding the authoritative copy of the cluster configuration and the one that can actually execute commands on the cluster and modify the cluster state. See more details under <i>Cluster configuration</i>.</dd> 
<dt>master_candidate</dt> 
<dd>The node receives the full cluster configuration (configuration file and jobs) and can become a master via the <b>gnt-cluster</b> <b>master-failover</b> command. Nodes that are not in this state cannot transition into the master role due to missing state.</dd> 
<dt>regular</dt> 
<dd>This the normal state of a node.</dd> 
<dt>drained</dt> 
<dd>Nodes in this state are functioning normally but cannot receive new instances, because the intention is to set them to <i>offline</i> or remove them from the cluster.</dd> 
<dt>offline</dt> 
<dd>These nodes are still recorded in the Ganeti configuration, but except for the master daemon startup voting procedure, they are not actually contacted by the master. This state was added in order to allow broken machines (that are being repaired) to remain in the cluster but without creating problems.</dd>
</dl> <h3>Node flags</h3>
<p>Nodes have two flags which govern which roles they can take:</p>
<dl> 
<dt>master_capable</dt> 
<dd>The node can become a master candidate, and furthermore the master node. When this flag is disabled, the node cannot become a candidate; this can be useful for special networking cases, or less reliable hardware.</dd> 
<dt>vm_capable</dt> 
<dd>The node can host instances. When enabled (the default state), the node will participate in instance allocation, capacity calculation, etc. When disabled, the node will be skipped in many cluster checks and operations.</dd>
</dl> <h3>Node Parameters</h3>
<p>The ndparams refer to node parameters. These can be set as defaults on cluster and node group levels, but they take effect for nodes only.</p>
<p>Currently we support the following node parameters:</p>
<dl> 
<dt>oob_program</dt> 
<dd>Path to an executable used as the out-of-band helper. It needs to implement the corresponding interface; in particular, in needs to support the power-on, power-off, power-cycle, power-status, and health commands. The full specification can be found in the Ganeti Node OOB Management Framework design document (implemented in Ganeti 2.4). Design documents are also available online on http://docs.ganeti.org/.</dd> 
<dt>spindle_count</dt> 
<dd>This should reflect the I/O performance of local attached storage (e.g. for &quot;file&quot;, &quot;plain&quot; and &quot;drbd&quot; disk templates). It doesn't have to match the actual spindle count of (any eventual) mechanical hard-drives, its meaning is site-local and just the relative values matter.</dd> 
<dt>exclusive_storage</dt> 
<dd>When this Boolean flag is enabled, physical disks on the node are assigned to instance disks in an exclusive manner, so as to lower I/O interference between instances. This parameter cannot be set on individual nodes, as its value must be the same within each node group. The Partitioned Ganeti design document (implemented in Ganeti 2.9) contains more details.</dd> 
<dt>ovs</dt> 
<dd>When this Boolean flag is enabled, OpenvSwitch will be used as the network layer. This will cause the initialization of OpenvSwitch on the nodes when added to the cluster. Per default this is not enabled.</dd> 
<dt>ovs_name</dt> 
<dd>When ovs is enabled, this parameter will represent the name of the OpenvSwitch to generate and use. This will default to switch1.</dd> 
<dt>ovs_link</dt> 
<dd>When ovs is enabled, a OpenvSwitch will be initialized on new nodes and will have this as its connection to the outside. This parameter is not set per default, as it depends very much on the specific setup.</dd> 
<dt>ssh_port</dt> 
<dd>The port used for SSH connections to nodes belonging to a group. The user is responsible for properly configuring the ports of SSH daemons on machines prior to adding them as Ganeti nodes or when modifying the parameter value of an existing group. Note that using non-standard SSH ports and downgrading to an older Ganeti version that doesn't support ssh_port will break the cluster.</dd>
</dl> <h3>Hypervisor State Parameters</h3>
<p>Using --hypervisor-state you can set hypervisor specific states.</p>
<p>The format is: hypervisor:option=value.</p>
<p>Currently we support the following hypervisor state values:</p>
<dl> 
<dt>mem_total</dt> 
<dd>Total node memory, as discovered by this hypervisor</dd> 
<dt>mem_node</dt> 
<dd>Memory used by, or reserved for, the node itself; note that some hypervisors can report this in an authoritative way, other not</dd> 
<dt>mem_hv</dt> 
<dd>Memory used either by the hypervisor itself or lost due to instance allocation rounding; usually this cannot be precisely computed, but only roughly estimated</dd> 
<dt>cpu_total</dt> 
<dd>Total node cpu (core) count; usually this can be discovered automatically</dd> 
<dt>cpu_node</dt> 
<dd>Number of cores reserved for the node itself; this can either be discovered or set manually. Only used for estimating how many VCPUs are left for instances</dd>
</dl>
<p>Note that currently this option is unused by Ganeti; values will be recorded but will not influence the Ganeti operation.</p> <h3>Disk State Parameters</h3>
<p>Using --disk-state you can set disk specific states.</p>
<p>The format is: storage_type/identifier:option=value. Where we currently just support lvm as storage type. The identifier in this case is the LVM volume group. By default this is xenvg.</p>
<p>Currently we support the following hypervisor state values:</p>
<dl> 
<dt>disk_total</dt> 
<dd>Total disk size (usually discovered automatically)</dd> 
<dt>disk_reserved</dt> 
<dd>Reserved disk size; this is a lower limit on the free space, if such a limit is desired</dd> 
<dt>disk_overhead</dt> 
<dd>Disk that is expected to be used by other volumes (set via reserved_lvs); usually should be zero</dd>
</dl>
<p>Note that currently this option is unused by Ganeti; values will be recorded but will not influence the Ganeti operation.</p> <h3>Cluster configuration</h3>
<p>The master node keeps and is responsible for the cluster configuration. On the filesystem, this is stored under the /var/ganeti/lib directory, and if the master daemon is stopped it can be backed up normally.</p>
<p>The master daemon will replicate the configuration database called config.data and the job files to all the nodes in the master candidate role. It will also distribute a copy of some configuration values via the <i>ssconf</i> files, which are stored in the same directory and start with a ssconf_ prefix, to all nodes.</p> <h3>Jobs</h3>
<p>All cluster modification are done via jobs. A job consists of one or more opcodes, and the list of opcodes is processed serially. If an opcode fails, the entire job is failed and later opcodes are no longer processed. A job can be in one of the following states:</p>
<dl> 
<dt>queued</dt> 
<dd>The job has been submitted but not yet processed by the master daemon.</dd> 
<dt>waiting</dt> 
<dd>The job is waiting for for locks before the first of its opcodes.</dd> 
<dt>canceling</dt> 
<dd>The job is waiting for locks, but is has been marked for cancellation. It will not transition to <i>running</i>, but to <i>canceled</i>.</dd> 
<dt>running</dt> 
<dd>The job is currently being executed.</dd> 
<dt>canceled</dt> 
<dd>The job has been canceled before starting execution.</dd> 
<dt>success</dt> 
<dd>The job has finished successfully.</dd> 
<dt>error</dt> 
<dd>The job has failed during runtime, or the master daemon has been stopped during the job execution.</dd>
</dl> <h2>Common command line features</h2> <h3>Options</h3>
<p>Many Ganeti commands provide the following options. The availability for a certain command can be checked by calling the command using the --help option.</p>
<p><b>gnt-...</b> <i>command</i> [--dry-run] [--priority {low | normal | high}]</p>
<p>[--submit] [--print-jobid]</p>
<p>The --dry-run option can be used to check whether an operation would succeed.</p>
<p>The option --priority sets the priority for opcodes submitted by the command.</p>
<p>The --submit option is used to send the job to the master daemon but not wait for its completion. The job ID will be shown so that it can be examined using <b>gnt-job</b> <b>info</b>.</p>
<p>The --reason option allows to specify a reason for the submitted job. It is inherited by all jobs created by this job and intended to make it easier to track the reason why any given job exists. Some reason strings have special meanings:</p> <dl> 
<dt>rate-limit:*n*:*label*</dt> 
<dd>Assigns the job to a rate-limiting bucket identified by the combination of (n, label); that is rate-limit:4:mylabel and rate-limit:5:mylabel are different buckets. n must be a positive integer; label is an arbitrary ASCII string. The job scheduler will ensure that, for each rate-limiting bucket, there are at most n jobs belonging to that bucket that are running in parallel.</dd>
</dl> <p>The special-cases for reason strings above must be given in exactly the specified format; if they are preceded by other characters (whitespace included), they become normal reasons and have no special effect.</p>
<p>The --print-jobid option makes the command print the job id as first line on stdout, so that it is easy to parse by other programs.</p> <h3>Defaults</h3>
<p>For certain commands you can use environment variables to provide default command line arguments. Just assign the arguments as a string to the corresponding environment variable. The format of that variable name is <b>binary</b>_*command*. <b>binary</b> is the name of the gnt-* script all upper case and dashes replaced by underscores, and <i>command</i> is the command invoked on that script.</p>
<p>Currently supported commands are gnt-node list, gnt-group list and gnt-instance list. So you can configure default command line flags by setting GNT_NODE_LIST, GNT_GROUP_LIST and GNT_INSTANCE_LIST.</p> <h3>Debug options</h3>
<p>If the variable FORCE_LUXI_SOCKET is set, it will override the socket used for LUXI connections by command-line tools (gnt-*). This is useful mostly for debugging, and some operations won't work at all if, for example, you point this variable to the confd-supplied query socket and try to submit a job.</p>
<p>If the variable is set to the value master, it will connect to the correct path for the master daemon (even if, for example, split queries are enabled and this is a query operation). If set to query, it will always (try to) connect to the query socket, even if split queries are disabled. Otherwise, the value is taken to represent a filesystem path to the socket to use.</p> <h2>Field formatting</h2>
<p>Multiple ganeti commands use the same framework for tabular listing of resources (e.g. <b>gnt-instance list</b>, <b>gnt-node list</b>, <b>gnt-group</b> <b>list</b>, <b>gnt-debug locks</b>, etc.). For these commands, special states are denoted via a special symbol (in terse mode) or a string (in verbose mode):</p>
<dl> 
<dt>*, (offline)</dt> 
<dd>The node in question is marked offline, and thus it cannot be queried for data. This result is persistent until the node is de-offlined.</dd> 
<dt>?, (nodata)</dt> 
<dd>Ganeti expected to receive an answer from this entity, but the cluster RPC call failed and/or we didn't receive a valid answer; usually more information is available in the node daemon log (if the node is alive) or the master daemon log. This result is transient, and re-running command might return a different result.</dd> 
<dt>-, (unavail)</dt> 
<dd>The respective field doesn't make sense for this entity; e.g. querying a down instance for its current memory 'live' usage, or querying a non-vm_capable node for disk/memory data. This result is persistent, and until the entity state is changed via ganeti commands, the result won't change.</dd> 
<dt>??, (unknown)</dt> 
<dd>This field is not known (note that this is different from entity being unknown). Either you have mis-typed the field name, or you are using a field that the running Ganeti master daemon doesn't know. This result is persistent, re-running the command won't change it.</dd>
</dl> <h3>Key-value parameters</h3>
<p>Multiple options take parameters that are of the form key=value,key=value,... or category:key=value,.... Examples are the hypervisor parameters, backend parameters, etc. For these, it's possible to use values that contain commas by escaping with via a backslash (which needs two if not single-quoted, due to shell behaviour):</p>
<dl> 
 
<dd> <pre># gnt-instance modify -H kernel_path=an\\,example instance1
# gnt-instance modify -H kernel_path='an\,example' instance1
    </pre> </dd>
</dl>
<p>Additionally, the following non-string parameters can be passed. To pass the boolean value True, only mention the key (leaving out the equality sign and any value). To pass the boolean value False, again only mention the key, but prefix it with no_. To pass the special None value, again only mention the key, but prefix it with a single - sign.</p> <h3>Query filters</h3>
<p>Most commands listing resources (e.g. instances or nodes) support filtering. The filter language is similar to Python expressions with some elements from Perl. The language is not generic. Each condition must consist of a field name and a value (except for boolean checks), a field can not be compared to another field. Keywords are case-sensitive.</p>
<p>Examples (see below for syntax details):</p>
<dl> 
<dt>•</dt> 
<dd>List webservers:</dd>
<dd> <pre>gnt-instance list --filter 'name =* &quot;web*.example.com&quot;'
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>List instances with three or six virtual CPUs and whose primary nodes reside in groups starting with the string &quot;rack&quot;:</dd>
<dd> <pre>gnt-instance list --filter
  '(be/vcpus == 3 or be/vcpus == 6) and pnode.group =~ m/^rack/'
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Nodes hosting primary instances:</dd>
<dd> <pre>gnt-node list --filter 'pinst_cnt != 0'
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Nodes which aren't master candidates:</dd>
<dd> <pre>gnt-node list --filter 'not master_candidate'
    </pre> </dd></dl> <dl> 
<dt>•</dt> 
<dd>Short version for globbing patterns:</dd>
<dd> <pre>gnt-instance list '*.site1' '*.site2'
    </pre> </dd></dl> <p>Syntax in pseudo-BNF:</p>
<dl> 
 
<dd> <pre>&lt;quoted-string&gt; ::= /* String quoted with single or double quotes,
                       backslash for escaping */
&lt;integer&gt; ::= /* Number in base-10 positional notation */
&lt;re&gt; ::= /* Regular expression */
/*
  Modifier &quot;i&quot;: Case-insensitive matching, see
  http://docs.python.org/library/re#re.IGNORECASE
  Modifier &quot;s&quot;: Make the &quot;.&quot; special character match any character,
  including newline, see http://docs.python.org/library/re#re.DOTALL
*/
&lt;re-modifiers&gt; ::= /* empty */ | i | s
&lt;value&gt; ::= &lt;quoted-string&gt; | &lt;integer&gt;
&lt;condition&gt; ::=
  { /* Value comparison */
    &lt;field&gt; { == | != | &lt; | &lt;= | &gt;= | &gt; } &lt;value&gt;
    /* Collection membership */
    | &lt;value&gt; [ not ] in &lt;field&gt;
    /* Regular expressions (recognized delimiters
       are &quot;/&quot;, &quot;#&quot;, &quot;^&quot;, and &quot;|&quot;; backslash for escaping)
    */
    | &lt;field&gt; { =~ | !~ } m/&lt;re&gt;/&lt;re-modifiers&gt;
    /* Globbing */
    | &lt;field&gt; { =* | !* } &lt;quoted-string&gt;
    /* Boolean */
    | &lt;field&gt;
  }
&lt;filter&gt; ::=
  { [ not ] &lt;condition&gt; | ( &lt;filter&gt; ) }
  [ { and | or } &lt;filter&gt; ]
    </pre> </dd>
</dl>
<p>Operators:</p>
<dl> 
<dt><i>==</i></dt> 
<dd>Equality</dd> 
<dt><i>!=</i></dt> 
<dd>Inequality</dd> 
<dt><i>&lt;</i></dt> 
<dd>Less than</dd> 
<dt><i>&lt;=</i></dt> 
<dd>Less than or equal</dd> 
<dt><i>&gt;</i></dt> 
<dd>Greater than</dd> 
<dt><i>&gt;=</i></dt> 
<dd>Greater than or equal</dd> 
<dt><i>=~</i></dt> 
<dd>Pattern match using regular expression</dd> 
<dt><i>!~</i></dt> 
<dd>Logically negated from <i>=~</i></dd> 
<dt><i>=*</i></dt> 
<dd>Globbing, see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7), though only * and ? are supported</dd> 
<dt><i>!*</i></dt> 
<dd>Logically negated from <i>=*</i></dd> 
<dt><i>in</i>, <i>not in</i></dt> 
<dd>Collection membership and negation</dd>
</dl> <h2>Common daemon functionality</h2>
<p>All Ganeti daemons re-open the log file(s) when sent a SIGHUP signal. <b><a href="/docs/linux/man/8-logrotate/">logrotate</a></b>(8) can be used to rotate Ganeti's log files.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the <a href="https://github.com/ganeti/ganeti/issues">project's issue tracker</a> or contact the developers using the Ganeti mailing list.</p> <h2>SEE ALSO</h2>
<p>Ganeti overview and specifications: <b>ganeti</b>(7) (general overview), <b>ganeti-os-interface</b>(7) (guest OS definitions), <b>ganeti-extstorage-interface</b>(7) (external storage providers).</p>
<p>Ganeti commands: <b>gnt-cluster</b>(8) (cluster-wide commands), <b>gnt-job</b>(8) (job-related commands), <b>gnt-node</b>(8) (node-related commands), <b>gnt-instance</b>(8) (instance commands), <b>gnt-os</b>(8) (guest OS commands), <b>gnt-storage</b>(8) (storage commands), <b>gnt-group</b>(8) (node group commands), <b>gnt-backup</b>(8) (instance import/export commands), <b>gnt-debug</b>(8) (debug commands).</p>
<p>Ganeti daemons: <b>ganeti-watcher</b>(8) (automatic instance restarter), <b>ganeti-cleaner</b>(8) (job queue cleaner), <b>ganeti-noded</b>(8) (node daemon), <b>ganeti-rapi</b>(8) (remote API daemon).</p>
<p>Ganeti htools: <b>htools</b>(1) (generic binary), <b>hbal</b>(1) (cluster balancer), <b>hspace</b>(1) (capacity calculation), <b>hail</b>(1) (IAllocator plugin), <b>hscan</b>(1) (data gatherer from remote clusters), <b>hinfo</b>(1) (cluster information printer), <b>mon-collector</b>(7) (data collectors interface).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2015 Google Inc. All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
