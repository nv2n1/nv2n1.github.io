---
title: "gnt-node(8)"
name: "gnt-node"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-node/"
description: "gnt-node – Node administration"
---

<p>gnt-node - Node administration</p> <h2>Synopsis</h2>
<pre><code>gnt-node {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-node</b> is used for managing the (physical) nodes in the Ganeti system.</p> <h2>COMMANDS</h2> <h3>ADD</h3>
<p><b>add</b> [--readd] [{-s|--secondary-ip} <i>secondary_ip</i>]</p>
<p>[{-g|--node-group} <i>nodegroup</i>]</p>
<p>[--master-capable=yes|no] [--vm-capable=yes|no]</p>
<p>[--node-parameters <i>ndparams</i>]</p>
<p>[--disk-state <i>diskstate</i>]</p>
<p>[--hypervisor-state <i>hvstate</i>]</p>
<p>[--no-node-setup]</p>
<p>{<i>node-name</i>}</p>
<p>Adds the given node to the cluster.</p>
<p>This command is used to join a new node to the cluster. You will have to provide credentials to ssh as root to the node to be added. Forwarding of an ssh agent (the -A option of ssh) works, if an appropriate authorized key is set up on the node to be added. If the other node allows password authentication for root, another way of providing credentials is to provide the root password once asked for it. The command needs to be run on the Ganeti master.</p>
<p>Note that the command is potentially destructive, as it will forcibly join the specified host to the cluster, not paying attention to its current status (it could be already in a cluster, etc.)</p>
<p>The -s (--secondary-ip) is used in dual-home clusters and specifies the new node's IP in the secondary network. See the discussion in <b>gnt-cluster</b>(8) for more information.</p>
<p>In case you're re-adding a node after hardware failure, you can use the --readd parameter. In this case, you don't need to pass the secondary IP again, it will be reused from the cluster. Also, the drained and offline flags of the node will be cleared before re-adding it. Note that even for re-added nodes, a new SSH key is generated and distributed and previous Ganeti keys are removed from the machine.</p>
<p>The -g (--node-group) option is used to add the new node into a specific node group, specified by UUID or name. If only one node group exists you can skip this option, otherwise it's mandatory.</p>
<p>The --no-node-setup option that used to prevent Ganeti from performing the initial SSH setup on the new node is no longer valid. Instead, Ganeti considers the modify ssh setup configuration parameter (which is set using --no-ssh-init during cluster initialization) to determine whether or not to do the SSH setup on a new node or not. If this parameter is set to False, Ganeti will not touch the SSH keys or the authorized_keys file of the node at all. Using this option, it lies in the administrators responsibility to ensure SSH connectivity between the hosts by other means.</p>
<p>The vm_capable, master_capable, ndparams, diskstate and hvstate options are described in <b>ganeti</b>(7), and are used to set the properties of the new node.</p>
<p>The command performs some operations that change the state of the master and the new node, like copying certificates and starting the node daemon on the new node, or updating /etc/hosts on the master node. If the command fails at a later stage, it doesn't undo such changes. This should not be a problem, as a successful run of gnt-node add will bring everything back in sync.</p>
<p>If the node was previously part of another cluster and still has daemons running, the node-cleanup tool can be run on the machine to be added to clean remains of the previous cluster from the node.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node add node5.example.com
# gnt-node add -s 192.0.2.5 node5.example.com
# gnt-node add -g group2 -s 192.0.2.9 node9.group2.example.com
    </pre> </dd>
</dl> <h3>EVACUATE</h3>
<p><b>evacuate</b> [-f] [--early-release] [--submit] [--print-jobid]</p>
<p>[{-I|\--iallocator} *name* \| {-n|--new-secondary} <i>destination_node</i>]</p>
<p>[--ignore-soft-errors]</p>
<p>[{-p|\--primary-only} \| {-s|--secondary-only} ]</p>
<p> {<i>node</i>}</p>
<p>This command will move instances away from the given node. If --primary-only is given, only primary instances are evacuated, with --secondary-only only secondaries. If neither is given, all instances are evacuated. It works only for instances having a drbd disk template.</p>
<p>The new location for the instances can be specified in two ways:</p>
<ul> <li>as a single node for all instances, via the -n (--new-secondary) option</li> <li>or via the -I (--iallocator) option, giving a script name as parameter (or . to use the default allocator), so each instance will be in turn placed on the (per the script) optimal node</li>
</ul>
<p>The --early-release changes the code so that the old storage on node being evacuated is removed early (before the resync is completed) and the internal Ganeti locks are also released for both the current secondary and the new secondary, thus allowing more parallelism in the cluster operation. This should be used only when recovering from a disk failure on the current secondary (thus the old storage is already broken) or when the storage on the primary node is known to be fine (thus we won't need the old storage for potential recovery).</p>
<p>Note that this command is equivalent to using per-instance commands for each affected instance individually:</p>
<ul> <li>--primary-only is equivalent to performing gnt-instance migrate for every primary instance running on the node that can be migrated and gnt-instance failover for every primary instance that cannot be migrated.</li> <li>--secondary-only is equivalent to gnt-instance replace-disks in secondary node change mode (--new-secondary) for every DRBD instance that the node is a secondary for.</li> <li>when neither of the above is done a combination of the two cases is run</li>
</ul>
<p>Note that the iallocator currently only considers disk information of the default disk template, even if the instance's disk templates differ from that.</p>
<p>The --ignore-soft-errors option is passed through to the allocator.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node evacuate -I hail node3.example.com
    </pre> </dd>
</dl>
<p>Note that, due to an issue with the iallocator interface, evacuation of all instances at once is not yet implemented. Full evacuation can currently be achieved by sequentially evacuating primaries and secondaries. :</p>
<dl> 
 
<dd> <pre># gnt-node evacuate -p node3.example.com
# gnt-node evacuate -s node3.example.com
    </pre> </dd>
</dl> <h3>FAILOVER</h3>
<p><b>failover</b> [-f] [--ignore-consistency] {<i>node</i>}</p>
<p>This command will fail over all instances having the given node as primary to their secondary nodes. This works only for instances having a drbd disk template.</p>
<p>Note that failover will stop any running instances on the given node and restart them again on the new primary. See also FAILOVER in <b>gnt-instance</b>(8).</p>
<p>Normally the failover will check the consistency of the disks before failing over the instance. If you are trying to migrate instances off a dead node, this will fail. Use the --ignore-consistency option for this purpose.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node failover node1.example.com
    </pre> </dd>
</dl> <h3>INFO</h3>
<p><b>info</b> [<i>node</i>...]</p>
<p>Show detailed information about the nodes in the cluster. If you don't give any arguments, all nodes will be shown, otherwise the output will be restricted to the given names.</p> <h3>LIST</h3>
<p><b>list</b></p>
<p>[--no-headers] [--separator=*SEPARATOR*]</p>
<p>[--units=*UNITS*] [-v] [{-o|--output} <i>[+]FIELD,...</i>]</p>
<p>[--filter]</p>
<p>[<i>node-name</i>...]</p>
<p>Lists the nodes in the cluster.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The units used to display the numeric values in the output varies, depending on the options given. By default, the values will be formatted in the most appropriate unit. If the --separator option is given, then the values are shown in mebibytes to allow parsing by scripts. In both cases, the --units option can be used to enforce a given output unit.</p>
<p>Queries of nodes will be done in parallel with any running jobs. This might give inconsistent results for the free disk/memory.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o (--output) option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>bootid</dt> 
<dd>Random UUID renewed for each system reboot, can be used for detecting reboots by tracking changes</dd> 
<dt>cnodes</dt> 
<dd>Number of NUMA domains on node (if exported by hypervisor)</dd> 
<dt>cnos</dt> 
<dd>Number of logical processors used by the node OS (dom0 for Xen)</dd> 
<dt>csockets</dt> 
<dd>Number of physical CPU sockets (if exported by hypervisor)</dd> 
<dt>ctime</dt> 
<dd>Creation timestamp</dd> 
<dt>ctotal</dt> 
<dd>Number of logical processors</dd> 
<dt>custom_ndparams</dt> 
<dd>Custom node parameters</dd> 
<dt>dfree</dt> 
<dd>Available storage space in storage unit</dd> 
<dt>disk_state</dt> 
<dd>Disk state</dd> 
<dt>drained</dt> 
<dd>Whether node is drained</dd> 
<dt>dtotal</dt> 
<dd>Total storage space in storage unit used for instance disk allocation</dd> 
<dt>group</dt> 
<dd>Node group</dd> 
<dt>group.uuid</dt> 
<dd>UUID of node group</dd> 
<dt>hv_state</dt> 
<dd>Hypervisor state</dd> 
<dt>master</dt> 
<dd>Whether node is master</dd> 
<dt>master_candidate</dt> 
<dd>Whether node is a master candidate</dd> 
<dt>master_capable</dt> 
<dd>Whether node can become a master candidate</dd> 
<dt>mfree</dt> 
<dd>Memory available for instance allocations</dd> 
<dt>mnode</dt> 
<dd>Amount of memory used by node (dom0 for Xen)</dd> 
<dt>mtime</dt> 
<dd>Modification timestamp</dd> 
<dt>mtotal</dt> 
<dd>Total amount of memory of physical machine</dd> 
<dt>name</dt> 
<dd>Node name</dd> 
<dt>ndp/cpu_speed</dt> 
<dd>The &quot;cpu_speed&quot; node parameter</dd> 
<dt>ndp/exclusive_storage</dt> 
<dd>The &quot;exclusive_storage&quot; node parameter</dd> 
<dt>ndp/oob_program</dt> 
<dd>The &quot;oob_program&quot; node parameter</dd> 
<dt>ndp/ovs</dt> 
<dd>The &quot;ovs&quot; node parameter</dd> 
<dt>ndp/ovs_link</dt> 
<dd>The &quot;ovs_link&quot; node parameter</dd> 
<dt>ndp/ovs_name</dt> 
<dd>The &quot;ovs_name&quot; node parameter</dd> 
<dt>ndp/spindle_count</dt> 
<dd>The &quot;spindle_count&quot; node parameter</dd> 
<dt>ndp/ssh_port</dt> 
<dd>The &quot;ssh_port&quot; node parameter</dd> 
<dt>ndparams</dt> 
<dd>Merged node parameters</dd> 
<dt>offline</dt> 
<dd>Whether node is marked offline</dd> 
<dt>pinst_cnt</dt> 
<dd>Number of instances with this node as primary</dd> 
<dt>pinst_list</dt> 
<dd>List of instances with this node as primary</dd> 
<dt>pip</dt> 
<dd>Primary IP address</dd> 
<dt>powered</dt> 
<dd>Whether node is thought to be powered on</dd> 
<dt>role</dt> 
<dd>Node role; &quot;M&quot; for master, &quot;C&quot; for master candidate, &quot;R&quot; for regular, &quot;D&quot; for drained, &quot;O&quot; for offline</dd> 
<dt>serial_no</dt> 
<dd>Node object serial number, incremented on each modification</dd> 
<dt>sinst_cnt</dt> 
<dd>Number of instances with this node as secondary</dd> 
<dt>sinst_list</dt> 
<dd>List of instances with this node as secondary</dd> 
<dt>sip</dt> 
<dd>Secondary IP address</dd> 
<dt>spfree</dt> 
<dd>Available spindles in volume group (exclusive storage only)</dd> 
<dt>sptotal</dt> 
<dd>Total spindles in volume group (exclusive storage only)</dd> 
<dt>tags</dt> 
<dd>Tags</dd> 
<dt>uuid</dt> 
<dd>Node UUID</dd> 
<dt>vm_capable</dt> 
<dd>Whether node can host instances</dd>
</dl>
<p>If the value of the option starts with the character +, the new fields will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>Note that some of these fields are known from the configuration of the cluster (e.g. name, pinst, sinst, pip, sip) and thus the master does not need to contact the node for this data (making the listing fast if only fields from this set are selected), whereas the other fields are &quot;live&quot; fields and require a query to the cluster nodes.</p>
<p>Depending on the virtualization type and implementation details, the mtotal, mnode and mfree fields may have slightly varying meanings. For example, some solutions share the node memory with the pool of memory used for instances (KVM), whereas others have separate memory for the node and for the instances (Xen).</p>
<p>Note that the field 'dtotal' and 'dfree' refer to the storage type that is defined by the default disk template. The default disk template is the first on in the list of cluster-wide enabled disk templates and can be set with gnt-cluster modify. Currently, only the disk templates 'plain', 'drbd', 'file', and 'sharedfile' support storage reporting, for all others '0' is displayed.</p>
<p>If exactly one argument is given and it appears to be a query filter (see <b>ganeti</b>(7)), the query result is filtered accordingly. For ambiguous cases (e.g. a single field name as a filter) the --filter (-F) option forces the argument to be treated as a filter (e.g. gnt-node list -F master_candidate).</p>
<p>If no node names are given, then all nodes are queried. Otherwise, only the given nodes will be listed.</p> <h3>LIST-DRBD</h3>
<p><b>list-drbd</b> [--no-headers] [--separator=*SEPARATOR*] <i>node</i></p>
<p>Lists the mapping of DRBD minors for a given node. This outputs a static list of fields (it doesn't accept the --output option), as follows:</p>
<dl> 
<dt>Node</dt> 
<dd>The (full) name of the node we are querying</dd> 
<dt>Minor</dt> 
<dd>The DRBD minor</dd> 
<dt>Instance</dt> 
<dd>The instance the DRBD minor belongs to</dd> 
<dt>Disk</dt> 
<dd>The disk index that the DRBD minor belongs to</dd> 
<dt>Role</dt> 
<dd>Either primary or secondary, denoting the role of the node for the instance (note: this is not the live status of the DRBD device, but the configuration value)</dd> 
<dt>PeerNode</dt> 
<dd>The node that the minor is connected to on the other end</dd>
</dl>
<p>This command can be used as a reverse lookup (from node and minor) to a given instance, which can be useful when debugging DRBD issues.</p>
<p>Note that this command queries Ganeti via <b>ganeti-confd</b>(8), so it won't be available if support for confd has not been enabled at build time; furthermore, in Ganeti 2.6 this is only available via the Haskell version of confd (again selected at build time).</p> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>Lists available fields for nodes.</p> <h3>MIGRATE</h3>
<p><b>migrate</b> [-f] [--non-live] [--migration-mode=live|non-live]</p>
<p>[--ignore-ipolicy] [--submit] [--print-jobid] {<i>node</i>}</p>
<p>This command will migrate all instances having the given node as primary to their secondary nodes. This works only for instances having a drbd disk template.</p>
<p>As for the <b>gnt-instance migrate</b> command, the options --no-live, --migration-mode and --no-runtime-changes can be given to influence the migration type.</p>
<p>If --ignore-ipolicy is given any instance policy violations occurring during this operation are ignored.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node migrate node1.example.com
    </pre> </dd>
</dl> <h3>MODIFY</h3>
<p><b>modify</b> [-f] [--submit] [--print-jobid]</p>
<p>[{-C|--master-candidate} yes|no]</p>
<p>[{-D|\--drained} ``yes|no``] [{-O|--offline} yes|no]</p>
<p>[--master-capable=yes|no] [--vm-capable=yes|no] [--auto-promote]</p>
<p>[{-s|--secondary-ip} <i>secondary_ip</i>]</p>
<p>[--node-parameters <i>ndparams</i>]</p>
<p>[--node-powered=yes|no]</p>
<p>[--hypervisor-state <i>hvstate</i>]</p>
<p>[--disk-state <i>diskstate</i>]</p>
<p>{<i>node-name</i>}</p>
<p>This command changes the role of the node. Each options takes either a literal yes or no, and only one option should be given as yes. The meaning of the roles and flags are described in the manpage <b>ganeti</b>(7).</p>
<p>The option --node-powered can be used to modify state-of-record if it doesn't reflect the reality anymore.</p>
<p>In case a node is demoted from the master candidate role, the operation will be refused unless you pass the --auto-promote option. This option will cause the operation to lock all cluster nodes (thus it will not be able to run in parallel with most other jobs), but it allows automated maintenance of the cluster candidate pool. If locking all cluster node is too expensive, another option is to promote manually another node to master candidate before demoting the current one.</p>
<p>Example (setting a node offline, which will demote it from master candidate role if is in that role):</p>
<dl> 
 
<dd> <pre># gnt-node modify --offline=yes node1.example.com
    </pre> </dd>
</dl>
<p>The -s (--secondary-ip) option can be used to change the node's secondary ip. No drbd instances can be running on the node, while this operation is taking place. Remember that the secondary ip must be reachable from the master secondary ip, when being changed, so be sure that the node has the new IP already configured and active. In order to convert a cluster from single homed to multi-homed or vice versa --force is needed as well, and the target node for the first change must be the master.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example (setting the node back to online and master candidate):</p>
<dl> 
 
<dd> <pre># gnt-node modify --offline=no --master-candidate=yes node1.example.com
    </pre> </dd>
</dl> <h3>REMOVE</h3>
<p><b>remove</b> {<i>node-name</i>}</p>
<p>Removes a node from the cluster. Instances must be removed or migrated to another cluster before.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node remove node5.example.com
    </pre> </dd>
</dl> <h3>VOLUMES</h3>
<p><b>volumes</b> [--no-headers] [--human-readable]</p>
<p>[--separator=*SEPARATOR*] [{-o|--output} <i>FIELDS</i>]</p>
<p>[<i>node-name</i>...]</p>
<p>Lists all logical volumes and their physical disks from the node(s) provided.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The units used to display the numeric values in the output varies, depending on the options given. By default, the values will be formatted in the most appropriate unit. If the --separator option is given, then the values are shown in mebibytes to allow parsing by scripts. In both cases, the --units option can be used to enforce a given output unit.</p>
<p>The -o (--output) option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>node</dt> 
<dd>the node name on which the volume exists</dd> 
<dt>phys</dt> 
<dd>the physical drive (on which the LVM physical volume lives)</dd> 
<dt>vg</dt> 
<dd>the volume group name</dd> 
<dt>name</dt> 
<dd>the logical volume name</dd> 
<dt>size</dt> 
<dd>the logical volume size</dd> 
<dt>instance</dt> 
<dd>The name of the instance to which this volume belongs, or (in case it's an orphan volume) the character &quot;-&quot;</dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node volumes node5.example.com
Node              PhysDev   VG    Name                                 Size Instance
node1.example.com /dev/hdc1 xenvg instance1.example.com-sda_11000.meta 128  instance1.example.com
node1.example.com /dev/hdc1 xenvg instance1.example.com-sda_11001.data 256  instance1.example.com
    </pre> </dd>
</dl> <h3>LIST-STORAGE</h3>
<p><b>list-storage</b> [--no-headers] [--human-readable]</p>
<p>[--separator=*SEPARATOR*] [--storage-type=*STORAGE_TYPE*]</p>
<p>[{-o|--output} <i>FIELDS</i>]</p>
<p>[<i>node-name</i>...]</p>
<p>Lists the available storage units and their details for the given node(s).</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The units used to display the numeric values in the output varies, depending on the options given. By default, the values will be formatted in the most appropriate unit. If the --separator option is given, then the values are shown in mebibytes to allow parsing by scripts. In both cases, the --units option can be used to enforce a given output unit.</p>
<p>The --storage-type option can be used to choose a storage unit type. Possible choices are lvm-pv, lvm-vg, file, sharedfile and gluster.</p>
<p>The -o (--output) option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>node</dt> 
<dd>the node name on which the volume exists</dd> 
<dt>type</dt> 
<dd>the type of the storage unit (currently just what is passed in via --storage-type)</dd> 
<dt>name</dt> 
<dd>the path/identifier of the storage unit</dd> 
<dt>size</dt> 
<dd>total size of the unit; for the file type see a note below</dd> 
<dt>used</dt> 
<dd>used space in the unit; for the file type see a note below</dd> 
<dt>free</dt> 
<dd>available disk space</dd> 
<dt>allocatable</dt> 
<dd>whether we the unit is available for allocation (only lvm-pv can change this setting, the other types always report true)</dd>
</dl>
<p>Note that for the &quot;file&quot; type, the total disk space might not equal to the sum of used and free, due to the method Ganeti uses to compute each of them. The total and free values are computed as the total and free space values for the filesystem to which the directory belongs, but the used space is computed from the used space under that directory <i>only</i>, which might not be necessarily the root of the filesystem, and as such there could be files outside the file storage directory using disk space and causing a mismatch in the values.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre>node1# gnt-node list-storage node2
Node  Type   Name        Size Used   Free Allocatable
node2 lvm-pv /dev/sda7 673.8G 1.5G 672.3G Y
node2 lvm-pv /dev/sdb1 698.6G   0M 698.6G Y
    </pre> </dd>
</dl> <h3>MODIFY-STORAGE</h3>
<p><b>modify-storage</b> [--allocatable={yes|no}] [--submit] [--print-jobid]</p>
<p>{<i>node-name</i>} {<i>storage-type</i>} {<i>volume-name</i>}</p>
<p>Modifies storage volumes on a node. Only LVM physical volumes can be modified at the moment. They have a storage type of &quot;lvm-pv&quot;.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node modify-storage --allocatable no node5.example.com lvm-pv /dev/sdb1
    </pre> </dd>
</dl> <h3>REPAIR-STORAGE</h3>
<p><b>repair-storage</b> [--ignore-consistency] ]--submit]</p>
<p>{<i>node-name</i>} {<i>storage-type</i>} {<i>volume-name</i>}</p>
<p>Repairs a storage volume on a node. Only LVM volume groups can be repaired at this time. They have the storage type &quot;lvm-vg&quot;.</p>
<p>On LVM volume groups, <b>repair-storage</b> runs vgreduce --removemissing.</p>
<p><b>Caution:</b> Running this command can lead to data loss. Use it with care.</p>
<p>The --ignore-consistency option will ignore any inconsistent disks (on the nodes paired with this one). Use of this option is most likely to lead to data-loss.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-node repair-storage node5.example.com lvm-vg xenvg
    </pre> </dd>
</dl> <h3>POWERCYCLE</h3>
<p><b>powercycle</b> [--yes] [--force] [--submit] [--print-jobid] {<i>node-name</i>}</p>
<p>This command (tries to) forcefully reboot a node. It is a command that can be used if the node environment is broken, such that the admin can no longer login over SSH, but the Ganeti node daemon is still working.</p>
<p>Note that this command is not guaranteed to work; it depends on the hypervisor how effective is the reboot attempt. For Linux, this command requires the kernel option CONFIG_MAGIC_SYSRQ to be enabled.</p>
<p>The --yes option can be used to skip confirmation, while the --force option is needed if the target node is the master node.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>POWER</h3>
<p><b>power</b> [--force] [--ignore-status] [--all] [--power-delay] on|off|cycle|status [<i>node-name</i>...]</p>
<p>This command calls out to out-of-band management to change the power state of given node. With status you get the power status as reported by the out-of-band management script.</p>
<p>Note that this command will only work if the out-of-band functionality is configured and enabled on the cluster. If this is not the case, please use the <b>powercycle</b> command above.</p>
<p>Currently this only has effect for off and cycle. For safety, Ganeti will not allow either of these operations to be run on the master node. However, it will print a command line which can then be run manually on the master. Note that powering off the master is potentially dangerous, and Ganeti does not support doing this.</p>
<p>Providing --force will skip confirmations for the operation.</p>
<p>Providing --ignore-status will ignore the offline=N state of a node and continue with power off.</p>
<p>--power-delay specifies the time in seconds (factions allowed) waited between powering on the next node. This is by default 2 seconds but can increased if needed with this option.</p>
<p>The list of node names is optional. If not provided it will call out for every node in the cluster. Except for the off and cycle command where you've to explicit use --all to select all.</p> <h3>HEALTH</h3>
<p><b>health</b> [<i>node-name</i>...]</p>
<p>This command calls out to out-of-band management to ask for the health status of all or given nodes. The health contains the node name and then the items element with their status in a item=status manner. Where item is script specific and status can be one of OK, WARNING, CRITICAL or UNKNOWN. Items with status WARNING or CRITICAL are logged and annotated in the command line output.</p> <h3>RESTRICTED-COMMAND</h3>
<p><b>restricted-command</b> [-M] [--sync]</p>
<p>{ -g <i>group</i> <i>command</i> | <i>command</i> <i>node-name</i>... }</p>
<p>Executes a restricted command on the specified nodes. Restricted commands are not arbitrary, but must reside in /etc/ganeti/restricted-commands on a node, either as a regular file or as a symlink. The directory must be owned by root and not be world- or group-writable. If a command fails verification or otherwise fails to start, the node daemon log must be consulted for more detailed information.</p>
<p>Example for running a command on two nodes:</p>
<dl> 
 
<dd> <pre># gnt-node restricted-command mycommand \
  node1.example.com node2.example.com
    </pre> </dd>
</dl>
<p>The -g option can be used to run a command only on a specific node group, e.g.:</p>
<dl> 
 
<dd> <pre># gnt-node restricted-command -g default mycommand
    </pre> </dd>
</dl>
<p>The -M option can be used to prepend the node name to all command output lines. --sync forces the opcode to acquire the node lock(s) in exclusive mode.</p> <h3>Tags</h3> <h3>ADD-TAGS</h3>
<p><b>add-tags</b> [--from <i>file</i>] {<i>node-name</i>} {<i>tag</i>...}</p>
<p>Add tags to the given node. If any of the tags contains invalid characters, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, both sources will be used). A file name of - will be interpreted as stdin.</p> <h3>LIST-TAGS</h3>
<p><b>list-tags</b> {<i>node-name</i>}</p>
<p>List the tags of the given node.</p> <h3>REMOVE-TAGS</h3>
<p><b>remove-tags</b> [--from <i>file</i>] {<i>node-name</i>} {<i>tag</i>...}</p>
<p>Remove tags from the given node. If any of the tags are not existing on the node, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags to be removed will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, tags from both sources will be removed). A file name of - will be interpreted as stdin.</p> <h2>REPORTING BUGS</h2>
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
