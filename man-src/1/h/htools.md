---
title: "htools(1)"
name: "htools"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htools/"
description: "htools – Cluster allocation and placement tools for Ganeti"
---

<p>htools – Cluster allocation and placement tools for Ganeti</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>hbal</b></dt> 
<dd>cluster balancer</dd> 
<dt><b>hcheck</b></dt> 
<dd>cluster checker</dd> 
<dt><b>hspace</b></dt> 
<dd>cluster capacity computation</dd> 
<dt><b>hail</b></dt> 
<dd>IAllocator plugin</dd> 
<dt><b>hscan</b></dt> 
<dd>saves cluster state for later reuse</dd> 
<dt><b>hinfo</b></dt> 
<dd>cluster information printer</dd> 
<dt><b>hroller</b></dt> 
<dd>cluster rolling maintenance scheduler</dd>
</dl><h2>DESCRIPTION</h2>
<p>htools is a suite of tools designed to help with allocation/movement of instances and balancing of Ganeti clusters. htools is also the generic binary that must be symlinked or hardlinked under each tool's name in order to perform the different functions. Alternatively, the environment variable HTOOLS can be used to set the desired role.</p>
<p>Installed as hbal, it computes and optionally executes a suite of instance moves in order to balance the cluster.</p>
<p>Installed as hcheck, it preforms cluster checks and optionally simulates rebalancing with all the hbal options available.</p>
<p>Installed as hspace, it computes how many additional instances can be fit on a cluster, while maintaining N+1 status. It can run on models of existing clusters or of simulated clusters.</p>
<p>Installed as hail, it acts as an IAllocator plugin, i.e. it is used by Ganeti to compute new instance allocations and instance moves.</p>
<p>Installed as hscan, it scans the local or remote cluster state and saves it to files which can later be reused by the other roles.</p>
<p>Installed as hinfo, it prints information about the current cluster state.</p>
<p>Installed as hroller, it helps scheduling maintenances that require node reboots on a cluster.</p> <h2>COMMON OPTIONS</h2>
<p>Options behave the same in all program modes, but not all program modes support all options. Some common options are:</p>
<dl> 
<dt>-p, --print-nodes</dt> 
<dd>Prints the node status, in a format designed to allow the user to understand the node's most important parameters. If the command in question makes a cluster transition (e.g. balancing or allocation), then usually both the initial and final node status is printed.</dd>
</dl> <p>It is possible to customise the listed information by passing a comma-separated list of field names to this option (the field list is currently undocumented), or to extend the default field list by prefixing the additional field list with a plus sign. By default, the node list will contain the following information:</p>
<dl> 
<dt>F</dt> 
<dd>a character denoting the status of the node, with '-' meaning an offline node, '*' meaning N+1 failure and blank meaning a good node</dd> 
<dt>Name</dt> 
<dd>the node name</dd> 
<dt>t_mem</dt> 
<dd>the total node memory</dd> 
<dt>n_mem</dt> 
<dd>the memory used by the node itself</dd> 
<dt>i_mem</dt> 
<dd>the memory used by instances</dd> 
<dt>x_mem</dt> 
<dd>amount memory which seems to be in use but cannot be determined why or by which instance; usually this means that the hypervisor has some overhead or that there are other reporting errors</dd> 
<dt>f_mem</dt> 
<dd>the free node memory</dd> 
<dt>r_mem</dt> 
<dd>the reserved node memory, which is the amount of free memory needed for N+1 compliance</dd> 
<dt>t_dsk</dt> 
<dd>total disk</dd> 
<dt>f_dsk</dt> 
<dd>free disk</dd> 
<dt>pcpu</dt> 
<dd>the number of physical cpus on the node</dd> 
<dt>vcpu</dt> 
<dd>the number of virtual cpus allocated to primary instances</dd> 
<dt>pcnt</dt> 
<dd>number of primary instances</dd> 
<dt>scnt</dt> 
<dd>number of secondary instances</dd> 
<dt>p_fmem</dt> 
<dd>percent of free memory</dd> 
<dt>p_fdsk</dt> 
<dd>percent of free disk</dd> 
<dt>r_cpu</dt> 
<dd>ratio of virtual to physical cpus</dd> 
<dt>lCpu</dt> 
<dd>the dynamic CPU load (if the information is available)</dd> 
<dt>lMem</dt> 
<dd>the dynamic memory load (if the information is available)</dd> 
<dt>lDsk</dt> 
<dd>the dynamic disk load (if the information is available)</dd> 
<dt>lNet</dt> 
<dd>the dynamic net load (if the information is available)</dd>
</dl> <dl> 
<dt>-t <i>datafile</i>, --text-data=*datafile*</dt> 
<dd>Backend specification: the name of the file holding node and instance information (if not collecting via RAPI or LUXI). This or one of the other backends must be selected. The option is described in the man page <b>htools</b>(1).</dd>
</dl> <p>The file should contain text data, line-based, with single empty lines separating sections. In particular, an empty section is described by the empty string followed by the separating empty line, thus yielding two consecutive empty lines. So the number of empty lines does matter and cannot be changed arbitrarily. The lines themselves are column-based, with the pipe symbol (|) acting as separator.</p>
<p>The first section contains group data, with the following columns:</p>
<ul> <li>group name</li> <li>group uuid</li> <li>allocation policy</li> <li>tags (separated by comma)</li> <li>networks (UUID's, separated by comma)</li>
</ul>
<p>The second sections contains node data, with the following columns:</p>
<ul> <li>node name</li> <li>node total memory</li> <li>memory used by the node</li> <li>node free memory</li> <li>node total disk</li> <li>node free disk</li> <li>node physical cores</li> <li>offline/role field (Y for offline nodes, N for online non-master nodes, and M for the master node which is always online)</li> <li>group UUID</li> <li>node spindle count</li> <li>node tags</li> <li>exclusive storage value (Y if active, N otherwise)</li> <li>node free spindles</li> <li>virtual CPUs used by the node OS</li> <li>CPU speed relative to that of a standard node in the node group the node belongs to</li>
</ul>
<p>The third section contains instance data, with the fields:</p>
<ul> <li>instance name</li> <li>instance memory</li> <li>instance disk size</li> <li>instance vcpus</li> <li>instance status (in Ganeti's format, e.g. running or ERROR_down)</li> <li>instance auto_balance flag (see man page <b>gnt-instance</b>(8))</li> <li>instance primary node</li> <li>instance secondary node(s), if any</li> <li>instance disk type (e.g. plain or drbd)</li> <li>instance tags</li> <li>spindle use back-end parameter</li> <li>actual disk spindles used by the instance (it can be - when exclusive storage is not active)</li>
</ul>
<p>The fourth section contains the cluster tags, with one tag per line (no columns/no column processing).</p>
<p>The fifth section contains the ipolicies of the cluster and the node groups, in the following format (separated by |):</p>
<ul> <li>owner (empty if cluster, group name otherwise)</li> <li>standard, min, max instance specs; min and max instance specs are separated between them by a semicolon, and can be specified multiple times (min;max;min;max...); each of the specs contains the following values separated by commas:</li>
</ul> <ul> <li>memory size</li> <li>cpu count</li> <li>disk size</li> <li>disk count</li> <li>NIC count</li>
</ul> <ul> <li>disk templates</li> <li>vcpu ratio</li> <li>spindle ratio</li>
</ul> <dl> 
<dt>--mond=*yes|no*</dt> 
<dd>If given the program will query all MonDs to fetch data from the supported data collectors over the network.</dd> 
<dt>--mond-data <i>datafile</i></dt> 
<dd>The name of the file holding the data provided by MonD, to override querying MonDs over the network. This is mostly used for debugging. The file must be in JSON format and present an array of JSON objects , one for every node, with two members. The first member named node is the name of the node and the second member named reports is an array of report objects. The report objects must be in the same format as produced by the monitoring agent.</dd> 
<dt>--ignore-dynu</dt> 
<dd>If given, all dynamic utilisation information will be ignored by assuming it to be 0. This option will take precedence over any data passed by the -U option (available with hbal) or by the MonDs with the --mond and the --mond-data option.</dd> 
<dt>-m <i>cluster</i></dt> 
<dd>Backend specification: collect data directly from the <i>cluster</i> given as an argument via RAPI. If the argument doesn't contain a colon (:), then it is converted into a fully-built URL via prepending https:// and appending the default RAPI port, otherwise it is considered a fully-specified URL and used as-is.</dd> 
<dt>-L [<i>path</i>]</dt> 
<dd>Backend specification: collect data directly from the master daemon, which is to be contacted via LUXI (an internal Ganeti protocol). An optional <i>path</i> argument is interpreted as the path to the unix socket on which the master daemon listens; otherwise, the default path used by Ganeti (configured at build time) is used.</dd> 
<dt>-I|--ialloc-src <i>path</i></dt> 
<dd>Backend specification: load data directly from an iallocator request (as produced by Ganeti when doing an iallocator call). The iallocator request is read from specified path.</dd> 
<dt>--simulate <i>description</i></dt> 
<dd>Backend specification: instead of using actual data, build an empty cluster given a node description. The <i>description</i> parameter must be a comma-separated list of five elements, describing in order:</dd>
</dl> <ul> <li>the allocation policy for this node group (<i>preferred</i>, <i>allocable</i> or <i>unallocable</i>, or alternatively the short forms <i>p</i>, <i>a</i> or <i>u</i>)</li> <li>the number of nodes in the cluster</li> <li>the disk size of the nodes (default in mebibytes, units can be used)</li> <li>the memory size of the nodes (default in mebibytes, units can be used)</li> <li>the cpu core count for the nodes</li> <li>the spindle count for the nodes</li>
</ul>
<p>An example description would be <b>preferred,20,100G,16g,4,2</b> describing a 20-node cluster where each node has 100GB of disk space, 16GiB of memory, 4 CPU cores and 2 disk spindles. Note that all nodes must have the same specs currently.</p>
<p>This option can be given multiple times, and each new use defines a new node group. Hence different node groups can have different allocation policies and node count/specifications.</p> <dl> 
<dt>-v, --verbose</dt> 
<dd>Increase the output verbosity. Each usage of this option will increase the verbosity (currently more than 5 doesn't make sense) from the default of one.</dd> 
<dt>-q, --quiet</dt> 
<dd>Decrease the output verbosity. Each usage of this option will decrease the verbosity (less than zero doesn't make sense) from the default of one.</dd> 
<dt>-V, --version</dt> 
<dd>Just show the program version and exit.</dd>
</dl> <h3>UNITS</h3>
<p>Some options accept not simply numerical values, but numerical values together with a unit. By default, such unit-accepting options use mebibytes. Using the lower-case letters of <i>m</i>, <i>g</i> and <i>t</i> (or their longer equivalents of <i>mib</i>, <i>gib</i>, <i>tib</i>, for which case doesn't matter) explicit binary units can be selected. Units in the SI system can be selected using the upper-case letters of <i>M</i>, <i>G</i> and <i>T</i> (or their longer equivalents of <i>MB</i>, <i>GB</i>, <i>TB</i>, for which case doesn't matter).</p>
<p>More details about the difference between the SI and binary systems can be read in the <b><a href="/docs/linux/man/7-units/">units</a></b>(7) man page.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable HTOOLS can be used instead of renaming/symlinking the programs; simply set it to the desired role and then the name of the program is no longer used.</p> <h2>REPORTING BUGS</h2>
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
