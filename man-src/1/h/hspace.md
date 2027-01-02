---
title: "hspace(1)"
name: "hspace"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hspace/"
description: "hspace – Cluster space analyzer for Ganeti"
---

<p>hspace – Cluster space analyzer for Ganeti</p> <h2>SYNOPSIS</h2>
<p>hspace {backend options...} [algorithm options...] [request options...] [output options...] [-v... | -q]</p><p>hspace --version</p><p>Backend options:</p><p>{ -m cluster | -L[ path ] | -t data-file | --simulate spec | -I path }</p><p>Algorithm options:</p><p>[ --max-cpu *cpu-ratio* ] [ --min-disk *disk-ratio* ] [ -O *name...* ] [ --independent-groups ] [ --no-capacity-checks ]</p><p>Request options:</p><p>[--disk-template template ]</p><p>[--standard-alloc disk,ram,cpu ]</p><p>[--tiered-alloc disk,ram,cpu ]</p><p>Output options:</p><p>[--machine-readable[=*CHOICE*] ] [-p[fields]**]**</p><h2>DESCRIPTION</h2>
<p>hspace computes how many additional instances can be fit on a cluster, while maintaining N+1 status.</p>
<p>The program will try to place instances, all of the same size, on the cluster, until the point where we don't have any N+1 possible allocation. It uses the exact same allocation algorithm as the hail iallocator plugin in <i>allocate</i> mode.</p>
<p>The output of the program is designed either for human consumption (the default) or, when enabled with the --machine-readable option (described further below), for machine consumption. In the latter case, it is intended to interpreted as a shell fragment (or parsed as a <i>key=value</i> file). Options which extend the output (e.g. -p, -v) will output the additional information on stderr (such that the stdout is still parseable).</p>
<p>By default, the instance specifications will be read from the cluster; the options --standard-alloc and --tiered-alloc can be used to override them.</p>
<p>The following keys are available in the machine-readable output of the script (all prefixed with <i>HTS_</i>):</p>
<dl> 
<dt>SPEC_MEM, SPEC_DSK, SPEC_CPU, SPEC_RQN, SPEC_DISK_TEMPLATE, SPEC_SPN</dt> 
<dd>These represent the specifications of the instance model used for allocation (the memory, disk, cpu, requested nodes, disk template, spindles).</dd> 
<dt>TSPEC_INI_MEM, TSPEC_INI_DSK, TSPEC_INI_CPU, ...</dt> 
<dd>Only defined when the tiered mode allocation is enabled, these are similar to the above specifications but show the initial starting spec for tiered allocation.</dd> 
<dt>CLUSTER_MEM, CLUSTER_DSK, CLUSTER_CPU, CLUSTER_NODES, CLUSTER_SPN</dt> 
<dd>These represent the total memory, disk, CPU count, total nodes, and total spindles in the cluster.</dd> 
<dt>INI_SCORE, FIN_SCORE</dt> 
<dd>These are the initial (current) and final cluster score (see the hbal man page for details about the scoring algorithm).</dd> 
<dt>INI_INST_CNT, FIN_INST_CNT</dt> 
<dd>The initial and final instance count.</dd> 
<dt>INI_MEM_FREE, FIN_MEM_FREE</dt> 
<dd>The initial and final total free memory in the cluster (but this doesn't necessarily mean available for use).</dd> 
<dt>INI_MEM_AVAIL, FIN_MEM_AVAIL</dt> 
<dd>The initial and final total available memory for allocation in the cluster. If allocating redundant instances, new instances could increase the reserved memory so it doesn't necessarily mean the entirety of this memory can be used for new instance allocations.</dd> 
<dt>INI_MEM_RESVD, FIN_MEM_RESVD</dt> 
<dd>The initial and final reserved memory (for redundancy/N+1 purposes).</dd> 
<dt>INI_MEM_INST, FIN_MEM_INST</dt> 
<dd>The initial and final memory used for instances (actual runtime used RAM).</dd> 
<dt>INI_MEM_OVERHEAD, FIN_MEM_OVERHEAD</dt> 
<dd>The initial and final memory overhead, i.e. memory used for the node itself and unaccounted memory (e.g. due to hypervisor overhead).</dd> 
<dt>INI_MEM_EFF, HTS_INI_MEM_EFF</dt> 
<dd>The initial and final memory efficiency, represented as instance memory divided by total memory.</dd> 
<dt>INI_DSK_FREE, INI_DSK_AVAIL, INI_DSK_RESVD, INI_DSK_INST, INI_DSK_EFF</dt> 
<dd>Initial disk stats, similar to the memory ones.</dd> 
<dt>FIN_DSK_FREE, FIN_DSK_AVAIL, FIN_DSK_RESVD, FIN_DSK_INST, FIN_DSK_EFF</dt> 
<dd>Final disk stats, similar to the memory ones.</dd> 
<dt>INI_SPN_FREE, ..., FIN_SPN_FREE, ..</dt> 
<dd>Initial and final spindles stats, similar to memory ones.</dd> 
<dt>INI_CPU_INST, FIN_CPU_INST</dt> 
<dd>Initial and final number of virtual CPUs used by instances.</dd> 
<dt>INI_CPU_EFF, FIN_CPU_EFF</dt> 
<dd>The initial and final CPU efficiency, represented as the count of virtual instance CPUs divided by the total physical CPU count.</dd> 
<dt>INI_MNODE_MEM_AVAIL, FIN_MNODE_MEM_AVAIL</dt> 
<dd>The initial and final maximum per-node available memory. This is not very useful as a metric but can give an impression of the status of the nodes; as an example, this value restricts the maximum instance size that can be still created on the cluster.</dd> 
<dt>INI_MNODE_DSK_AVAIL, FIN_MNODE_DSK_AVAIL</dt> 
<dd>Like the above but for disk.</dd> 
<dt>TSPEC</dt> 
<dd>This parameter holds the pairs of specifications and counts of instances that can be created in the <i>tiered allocation</i> mode. The value of the key is a space-separated list of values; each value is of the form <i>memory,disk,vcpu,spindles=count</i> where the memory, disk and vcpu are the values for the current spec, and count is how many instances of this spec can be created. A complete value for this variable could be: <b>4096,102400,2,1=225</b> <b>2560,102400,2,1=20 512,102400,2,1=21</b>.</dd> 
<dt>KM_USED_CPU, KM_USED_NPU, KM_USED_MEM, KM_USED_DSK</dt> 
<dd>These represents the metrics of used resources at the start of the computation (only for tiered allocation mode). The NPU value is &quot;normalized&quot; CPU count, i.e. the number of virtual CPUs divided by the maximum ratio of the virtual to physical CPUs.</dd> 
<dt>KM_POOL_CPU, KM_POOL_NPU, KM_POOL_MEM, KM_POOL_DSK</dt> 
<dd>These represents the total resources allocated during the tiered allocation process. In effect, they represent how much is readily available for allocation.</dd> 
<dt>KM_UNAV_CPU, KM_POOL_NPU, KM_UNAV_MEM, KM_UNAV_DSK</dt> 
<dd>These represents the resources left over (either free as in unallocable or allocable on their own) after the tiered allocation has been completed. They represent better the actual unallocable resources, because some other resource has been exhausted. For example, the cluster might still have 100GiB disk free, but with no memory left for instances, we cannot allocate another instance, so in effect the disk space is unallocable. Note that the CPUs here represent instance virtual CPUs, and in case the <i>--max-cpu</i> option hasn't been specified this will be -1.</dd> 
<dt>ALLOC_USAGE</dt> 
<dd>The current usage represented as initial number of instances divided per final number of instances.</dd> 
<dt>ALLOC_COUNT</dt> 
<dd>The number of instances allocated (delta between FIN_INST_CNT and INI_INST_CNT).</dd> 
<dt>ALLOC_FAIL*_CNT</dt> 
<dd>For the last attempt at allocations (which would have increased FIN_INST_CNT with one, if it had succeeded), this is the count of the failure reasons per failure type; currently defined are FAILMEM, FAILDISK and FAILCPU which represent errors due to not enough memory, disk and CPUs, and FAILN1 which represents a non N+1 compliant cluster on which we can't allocate instances at all.</dd> 
<dt>ALLOC_FAIL_REASON</dt> 
<dd>The reason for most of the failures, being one of the above FAIL* strings.</dd> 
<dt>OK</dt> 
<dd>A marker representing the successful end of the computation, and having value &quot;1&quot;. If this key is not present in the output it means that the computation failed and any values present should not be relied upon.</dd>
</dl>
<p>Many of the INI_/FIN_ metrics will be also displayed with a TRL_ prefix, and denote the cluster status at the end of the tiered allocation run.</p>
<p>The human output format should be self-explanatory, so it is not described further.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p>
<dl> 
<dt>--disk-template <i>template</i></dt> 
<dd>Overrides the disk template for the instance read from the cluster; one of the Ganeti disk templates (e.g. plain, drbd, so on) should be passed in.</dd> 
<dt>--spindle-use <i>spindles</i></dt> 
<dd>Override the spindle use for the instance read from the cluster. The value can be 0 (for example for instances that use very low I/O), but not negative. For shared storage the value is ignored.</dd> 
<dt>--max-cpu=*cpu-ratio*</dt> 
<dd>The maximum virtual to physical cpu ratio, as a floating point number greater than or equal to one. For example, specifying <i>cpu-ratio</i> as <b>2.5</b> means that, for a 4-cpu machine, a maximum of 10 virtual cpus should be allowed to be in use for primary instances. A value of exactly one means there will be no over-subscription of CPU (except for the CPU time used by the node itself), and values below one do not make sense, as that means other resources (e.g. disk) won't be fully utilised due to CPU restrictions.</dd> 
<dt>--min-disk=*disk-ratio*</dt> 
<dd>The minimum amount of free disk space remaining, as a floating point number. For example, specifying <i>disk-ratio</i> as <b>0.25</b> means that at least one quarter of disk space should be left free on nodes.</dd> 
<dt>--independent-groups</dt> 
<dd>Consider all groups independent. That is, if a node that is not N+1 happy is found, ignore its group, but still do allocation in the other groups. The default is to not try allocation at all, if some not N+1 happy node is found.</dd> 
<dt>--accept-existing-errors</dt> 
<dd>This is a strengthened form of --independent-groups. It tells hspace to ignore the presence of not N+1 happy nodes and just allocate on all other nodes without introducing new N+1 violations. Note that this tends to overestimate the capacity, as instances still have to be moved away from the existing not N+1 happy nodes.</dd> 
<dt>--no-capacity-checks</dt> 
<dd>Normally, hspace will only consider those allocations where all instances of a node can immediately restarted should that node fail. With this option given, hspace will check only N+1 redundancy for DRBD instances.</dd> 
<dt>-l <i>rounds</i>, --max-length=*rounds*</dt> 
<dd>Restrict the number of instance allocations to this length. This is not very useful in practice, but can be used for testing hspace itself, or to limit the runtime for very big clusters.</dd> 
<dt>-p, --print-nodes</dt> 
<dd>Prints the before and after node status, in a format designed to allow the user to understand the node's most important parameters. See the man page <b>htools</b>(1) for more details about this option.</dd> 
<dt>-O <i>name</i></dt> 
<dd>This option (which can be given multiple times) will mark nodes as being <i>offline</i>. This means a couple of things:</dd>
</dl> <ul> <li>instances won't be placed on these nodes, not even temporarily; e.g. the <i>replace primary</i> move is not available if the secondary node is offline, since this move requires a failover.</li> <li>these nodes will not be included in the score calculation (except for the percentage of instances on offline nodes)</li>
</ul>
<p>Note that the algorithm will also mark as offline any nodes which are reported by RAPI as such, or that have &quot;?&quot; in file-based input in any numeric fields.</p> <dl> 
<dt>-S <i>filename</i>, --save-cluster=*filename*</dt> 
<dd>If given, the state of the cluster at the end of the allocation is saved to a file named <i>filename.alloc</i>, and if tiered allocation is enabled, the state after tiered allocation will be saved to <i>filename.tiered</i>. This allows re-feeding the cluster state to either hspace itself (with different parameters) or for example hbal, via the -t option.</dd> 
<dt>-t <i>datafile</i>, --text-data=*datafile*</dt> 
<dd>Backend specification: the name of the file holding node and instance information (if not collecting via RAPI or LUXI). This or one of the other backends must be selected. The option is described in the man page <b>htools</b>(1).</dd> 
<dt>-m <i>cluster</i></dt> 
<dd>Backend specification: collect data directly from the <i>cluster</i> given as an argument via RAPI. The option is described in the man page <b>htools</b>(1).</dd> 
<dt>-L [<i>path</i>]</dt> 
<dd>Backend specification: collect data directly from the master daemon, which is to be contacted via LUXI (an internal Ganeti protocol). The option is described in the man page <b>htools</b>(1).</dd> 
<dt>--simulate <i>description</i></dt> 
<dd>Backend specification: similar to the <b>-t</b> option, this allows overriding the cluster data with a simulated cluster. For details about the description, see the man page <b>htools</b>(1).</dd> 
<dt>--standard-alloc <i>disk,ram,cpu</i></dt> 
<dd>This option overrides the instance size read from the cluster for the <i>standard</i> allocation mode, where we simply allocate instances of the same, fixed size until the cluster runs out of space.</dd>
</dl> <p>The specification given is similar to the <i>--simulate</i> option and it holds:</p>
<ul> <li>the disk size of the instance (units can be used)</li> <li>the memory size of the instance (units can be used)</li> <li>the vcpu count for the instance</li>
</ul>
<p>An example description would be <i>100G,4g,2</i> describing an instance specification of 100GB of disk space, 4GiB of memory and 2 VCPUs.</p> <dl> 
<dt>--tiered-alloc <i>disk,ram,cpu</i></dt> 
<dd>This option overrides the instance size for the <i>tiered</i> allocation mode. In this mode, the algorithm starts from the given specification and allocates until there is no more space; then it decreases the specification and tries the allocation again. The decrease is done on the metric that last failed during allocation. The argument should have the same format as for --standard-alloc.</dd>
</dl> <p>Also note that the normal allocation and the tiered allocation are independent, and both start from the initial cluster state; as such, the instance count for these two modes are not related one to another.</p> <dl> 
<dt>--machine-readable[=*choice*]</dt> 
<dd>By default, the output of the program is in &quot;human-readable&quot; format, i.e. text descriptions. By passing this flag you can either enable (--machine-readable or --machine-readable=yes) or explicitly disable (--machine-readable=no) the machine readable format described above.</dd> 
<dt>-v, --verbose</dt> 
<dd>Increase the output verbosity. Each usage of this option will increase the verbosity (currently more than 2 doesn't make sense) from the default of one.</dd> 
<dt>-q, --quiet</dt> 
<dd>Decrease the output verbosity. Each usage of this option will decrease the verbosity (less than zero doesn't make sense) from the default of one.</dd> 
<dt>-V, --version</dt> 
<dd>Just show the program version and exit.</dd>
</dl> <h3>UNITS</h3>
<p>By default, all unit-accepting options use mebibytes. Using the lower-case letters of <i>m</i>, <i>g</i> and <i>t</i> (or their longer equivalents of <i>mib</i>, <i>gib</i>, <i>tib</i>, for which case doesn't matter) explicit binary units can be selected. Units in the SI system can be selected using the upper-case letters of <i>M</i>, <i>G</i> and <i>T</i> (or their longer equivalents of <i>MB</i>, <i>GB</i>, <i>TB</i>, for which case doesn't matter).</p>
<p>More details about the difference between the SI and binary systems can be read in the <b><a href="/docs/linux/man/7-units/">units</a></b>(7) man page.</p> <h2>EXIT STATUS</h2>
<p>The exist status of the command will be zero, unless for some reason the algorithm fatally failed (e.g. wrong node or instance data).</p> <h2>BUGS</h2>
<p>The algorithm is highly dependent on the number of nodes; its runtime grows exponentially with this number, and as such is impractical for really big clusters.</p>
<p>The algorithm doesn't rebalance the cluster or try to get the optimal fit; it just allocates in the best place for the current step, without taking into consideration the impact on future placements.</p> <h2>REPORTING BUGS</h2>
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
