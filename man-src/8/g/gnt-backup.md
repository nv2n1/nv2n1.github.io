---
title: "gnt-backup(8)"
name: "gnt-backup"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-backup/"
description: "gnt-backup – Ganeti instance import/export"
---

<p>gnt-backup - Ganeti instance import/export</p> <h2>Synopsis</h2>
<pre><code>gnt-backup {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-backup</b> is used for importing and exporting instances and their configuration from a Ganeti system. It is useful for backing up instances and also to migrate them between clusters.</p> <h2>COMMANDS</h2> <h3>EXPORT</h3>
<p><b>export</b> {-n <i>node-name</i>}</p>
<p>[--shutdown-timeout=*N*] [--noshutdown] [--remove-instance]</p>
<p>[--ignore-remove-failures] [--submit] [--print-jobid]</p>
<p>[--transport-compression=*compression-mode*]</p>
<p>[--zero-free-space] [--zeroing-timeout-fixed]</p>
<p>[--zeroing-timeout-per-mib] [--long-sleep]</p>
<p>{<i>instance-name</i>}</p>
<p>Exports an instance to the target node. All the instance data and its configuration will be exported under the /var/lib/ganeti/export/$instance directory on the target node.</p>
<p>The --transport-compression option is used to specify which compression mode is used to try and speed up moves during the export. Valid values are 'none', and any values defined in the 'compression_tools' cluster parameter.</p>
<p>The --shutdown-timeout is used to specify how much time (in seconds) to wait before forcing the shutdown (xl destroy in xen, killing the kvm process, for kvm). By default two minutes are given to each instance to stop.</p>
<p>The --noshutdown option will create a snapshot disk of the instance without shutting it down first. While this is faster and involves no downtime, it cannot be guaranteed that the instance data will be in a consistent state in the exported dump.</p>
<p>The --remove option can be used to remove the instance after it was exported. This is useful to make one last backup before removing the instance.</p>
<p>The --zero-free-space option can be used to zero the free space of the instance prior to exporting it, saving space if compression is used. The --zeroing-timeout-fixed and --zeroing-timeout-per-mib options control the timeout, the former determining the minimum time to wait, and the latter how much longer to wait per MiB of data the instance has.</p>
<p>The --long-sleep option allows Ganeti to keep the instance shut down for the entire duration of the export if necessary. This is needed if snapshots are not supported by the underlying storage type, or if the creation of snapshots fails for some reason - e.g. lack of space.</p>
<p>Should the snapshotting or transfer of any of the instance disks fail, the backup will not complete and any previous backups will be preserved. The exact details of the failures will be shown during the command execution (and will be stored in the job log). It is recommended that for any non-zero exit code, the backup is considered invalid, and retried.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-backup export -n node1.example.com instance3.example.com
    </pre> </dd>
</dl> <h3>IMPORT</h3>
<p><b>import</b></p>
<p>{-n <i>node[:secondary-node]</i> | --iallocator <i>name</i>}</p>
<p>[--compress=*compression-mode*]</p>
<p>[--disk <i>N</i>:size=*VAL* [,vg=*VG*], [,mode=*ro|rw*]...]</p>
<p>[--net <i>N</i> [:options...] | --no-nics]</p>
<p>[-B <i>BEPARAMS</i>]</p>
<p>[-H <i>HYPERVISOR</i> [: option=*value*... ]]</p>
<p>[--src-node=*source-node*] [--src-dir=*source-dir*]</p>
<p>[-t [diskless | plain | drbd | file]]</p>
<p>[--identify-defaults]</p>
<p>[--ignore-ipolicy]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>instance-name</i>}</p>
<p>Imports a new instance from an export residing on <i>source-node</i> in <i>source-dir</i>. <i>instance-name</i> must be in DNS and resolve to a IP in the same network as the nodes in the cluster. If the source node and directory are not passed, the last backup in the cluster is used, as visible with the <b>list</b> command.</p>
<p>The disk option specifies the parameters for the disks of the instance. The numbering of disks starts at zero. For each disk, at least the size needs to be given, and optionally the access mode (read-only or the default of read-write) and LVM volume group can also be specified. The size is interpreted (when no unit is given) in mebibytes. You can also use one of the suffixes m, g or t to specify the exact the units used; these suffixes map to mebibytes, gibibytes and tebibytes.</p>
<p>Alternatively, a single-disk instance can be created via the -s option which takes a single argument, the size of the disk. This is similar to the Ganeti 1.2 version (but will only create one disk).</p>
<p>If no disk information is passed, the disk configuration saved at export time will be used.</p>
<p>The minimum disk specification is therefore empty (export information will be used), a single disk can be specified as --disk 0:size=20G (or -s 20G when using the -s option), and a three-disk instance can be specified as --disk 0:size=20G --disk 1:size=4G --disk 2:size=100G.</p>
<p>The NICs of the instances can be specified via the --net option. By default, the NIC configuration of the original (exported) instance will be reused. Each NIC can take up to three parameters (all optional):</p>
<dl> 
<dt>mac</dt> 
<dd>either a value or generate to generate a new unique MAC, or auto to reuse the old MAC</dd> 
<dt>ip</dt> 
<dd>specifies the IP address assigned to the instance from the Ganeti side (this is not necessarily what the instance will use, but what the node expects the instance to use)</dd> 
<dt>mode</dt> 
<dd>specifies the connection mode for this NIC: routed, bridged or openvswitch</dd> 
<dt>link</dt> 
<dd>in bridged and openvswitch mode specifies the interface to attach this NIC to, in routed mode it's intended to differentiate between different routing tables/instance groups (but the meaning is dependent on the network script in use, see <b>gnt-cluster</b>(8) for more details)</dd>
</dl>
<p>Of these mode and link are NIC parameters, and inherit their default at cluster level.</p>
<p>If no network is desired for the instance, you should create a single empty NIC and delete it afterwards via <b>gnt-instance modify --net</b> <b>delete</b>.</p>
<p>The -B option specifies the backend parameters for the instance. If no such parameters are specified, the values are inherited from the export. Possible parameters are:</p>
<dl> 
<dt>maxmem</dt> 
<dd>the maximum memory size of the instance; as usual, suffixes can be used to denote the unit, otherwise the value is taken in mebibytes</dd> 
<dt>minmem</dt> 
<dd>the minimum memory size of the instance; as usual, suffixes can be used to denote the unit, otherwise the value is taken in mebibytes</dd> 
<dt>vcpus</dt> 
<dd>the number of VCPUs to assign to the instance (if this value makes sense for the hypervisor)</dd> 
<dt>auto_balance</dt> 
<dd>whether the instance is considered in the N+1 cluster checks (enough redundancy in the cluster to survive a node failure)</dd> 
<dt>always_failover</dt> 
<dd>True or False, whether the instance must be failed over (shut down and rebooted) always or it may be migrated (briefly suspended)</dd>
</dl>
<p>The -t options specifies the disk layout type for the instance. If not passed, the configuration of the original instance is used. The available choices are:</p>
<dl> 
<dt>diskless</dt> 
<dd>This creates an instance with no disks. Its useful for testing only (or other special cases).</dd> 
<dt>plain</dt> 
<dd>Disk devices will be logical volumes.</dd> 
<dt>drbd</dt> 
<dd>Disk devices will be drbd (version 8.x) on top of lvm volumes.</dd> 
<dt>file</dt> 
<dd>Disk devices will be backed up by files, under the cluster's default file storage directory. By default, each instance will get a directory (as its own name) under this path, and each disk is stored as individual files in this (instance-specific) directory.</dd>
</dl>
<p>The --iallocator option specifies the instance allocator plugin to use. If you pass in this option the allocator will select nodes for this instance automatically, so you don't need to pass them with the -n option. For more information please refer to the instance allocator documentation.</p>
<p>The optional second value of the --node is used for the drbd template and specifies the remote node.</p>
<p>The --compress option is used to specify which compression mode is used for moves during the import. Valid values are 'none' (the default) and 'gzip'.</p>
<p>The --src-dir option allows importing instances from a directory below /var/lib/ganeti/export.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>Since many of the parameters are by default read from the exported instance information and used as such, the new instance will have all parameters explicitly specified, the opposite of a newly added instance which has most parameters specified via cluster defaults. To change the import behaviour to recognize parameters whose saved value matches the current cluster default and mark it as such (default value), pass the --identify-defaults option. This will affect the hypervisor, backend and NIC parameters, both read from the export file and passed in via the command line.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example for identical instance import:</p>
<dl> 
 
<dd> <pre># gnt-backup import -n node1.example.com instance3.example.com
    </pre> </dd>
</dl>
<p>Explicit configuration example:</p>
<dl> 
 
<dd> <pre># gnt-backup import -t plain --disk 0:size=1G -B memory=512 \
&gt; -n node1.example.com \
&gt; instance3.example.com
    </pre> </dd>
</dl> <h3>LIST</h3>
<p><b>list</b> [--node=*NODE*] [--no-headers] [--separator=*SEPARATOR*]</p>
<p>[-o <i>[+]FIELD,...</i>]</p>
<p>Lists the exports currently available in the default directory in all the nodes of the current cluster, or optionally only a subset of them specified using the --node option (which can be used multiple times)</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -o option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>export</dt> 
<dd>Export name</dd> 
<dt>node</dt> 
<dd>Node name</dd>
</dl>
<p>If the value of the option starts with the character +, the new fields will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-backup list --node node1 --node node2
    </pre> </dd>
</dl> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>Lists available fields for exports.</p> <h3>REMOVE</h3>
<p><b>remove</b> {<i>instance-name</i>}</p>
<p>Removes the backup for the given instance name, if any. If the backup was for a deleted instance, it is needed to pass the FQDN of the instance, and not only the short hostname.</p> <h2>REPORTING BUGS</h2>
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
