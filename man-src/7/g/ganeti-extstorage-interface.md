---
title: "ganeti-extstorage-interface(7)"
name: "ganeti-extstorage-interface"
section: "7"
letter: "g"
url: "/docs/linux/man/7-ganeti-extstorage-interface/"
description: "ganeti-extstorage-interface – Specifications for ExtStorage providers"
---

<p>ganeti-extstorage-interface - Specifications for ExtStorage providers</p> <h2>DESCRIPTION</h2>
<p>The method for supporting external shared storage in Ganeti is to have an ExtStorage provider for each external shared storage hardware type. The ExtStorage provider is a set of files (executable scripts and text files), contained inside a directory which is named after the provider. This directory must be present across all nodes of a nodegroup (Ganeti doesn't replicate it), in order for the provider to be usable by Ganeti for this nodegroup (valid). The external shared storage hardware should also be accessible by all nodes of this nodegroup too.</p> <h2>REFERENCE</h2>
<p>There are eight required files: <i>create</i>, <i>attach</i>, <i>detach</i>, <i>remove</i>, <i>grow</i>, <i>setinfo</i>, <i>verify</i>, (executables) and <i>parameters.list</i> (text file).</p>
<p>There are also three optional files: <i>open</i>, <i>close</i>, and <i>snapshot</i> (executables).</p> <h3>Common environment</h3>
<p>All commands will get their input via environment variables. A common set of variables will be exported for all commands, and some commands might have extra variables. Note that all counts are zero-based.</p>
<p>Since Ganeti version 2.5, the environment will be cleaned up before being passed to scripts, therefore they will not inherit the environment in with which the ganeti node daemon was started. If you depend on any environment variables (non-Ganeti), then you will need to define or source them appropriately.</p>
<dl> 
<dt>VOL_NAME</dt> 
<dd>The name of the volume. This is unique for Ganeti and it uses it to refer to a specific volume inside the external storage. Its format is UUID.ext.diskX where UUID is produced by Ganeti and is unique inside the Ganeti context. X is the number of the disk count.</dd> 
<dt>VOL_SIZE</dt> 
<dd>Available only to the <b>create</b> and <b>grow</b> scripts. The volume's size in mebibytes.</dd> 
<dt>VOL_NEW_SIZE</dt> 
<dd>Available only to the <b>grow</b> script. It declares the new size of the volume after grow (in mebibytes). To find the amount of grow, the script should calculate the number VOL_NEW_SIZE - VOL_SIZE.</dd> 
<dt>EXTP<i>name</i></dt> 
<dd>Each ExtStorage parameter (see below) will be exported in its own variable, prefixed with EXTP_, and upper-cased. For example, a fromsnap parameter will be exported as EXTP_FROMSNAP.</dd> 
<dt>VOL_METADATA</dt> 
<dd>Available only to the <b>setinfo</b> script. A string containing metadata to be associated with the volume. Currently, Ganeti sets this value to originstname+X where X is the instance's name.</dd> 
<dt>VOL_CNAME</dt> 
<dd>The human-readable name of the Disk config object (optional).</dd> 
<dt>VOL_UUID</dt> 
<dd>The uuid of the Disk config object.</dd> 
<dt>VOL_SNAPSHOT_NAME</dt> 
<dd>The name of the volume's snapshot.</dd> 
<dt>VOL_SNAPSHOT_SIZE</dt> 
<dd>The size of the volume's snapshot.</dd> 
<dt>VOL_OPEN_EXCLUSIVE</dt> 
<dd>Whether the volume will be opened for exclusive access or not. This will be False (denoting shared access) during migration.</dd>
</dl> <h2>EXECUTABLE SCRIPTS</h2> <h3>create</h3>
<p>The <b>create</b> command is used for creating a new volume inside the external storage. The VOL_NAME denotes the volume's name, which should be unique. After creation, Ganeti will refer to this volume by this name for all other actions.</p>
<p>Ganeti produces this name dynamically and ensures its uniqueness inside the Ganeti context. Therefore, you should make sure not to provision manually additional volumes inside the external storage with this type of name, because this will lead to conflicts and possible loss of data.</p>
<p>The VOL_SIZE variable denotes the size of the new volume to be created in mebibytes.</p>
<p>If the script ends successfully, a new volume of size VOL_SIZE should exist inside the external storage. e.g:: a lun inside a NAS appliance.</p>
<p>The script returns 0 on success.</p> <h3>attach</h3>
<p>This command is used in order to make an already created volume visible to the physical node which will host the instance. This is done by mapping the already provisioned volume to a block device inside the host node.</p>
<p>The VOL_NAME variable denotes the volume to be mapped.</p>
<p>After successful attachment the script returns to its stdout a string, which is the full path of the block device to which the volume is mapped. e.g:: /dev/dummy1</p>
<p>When attach returns, this path should be a valid block device on the host node.</p>
<p>The attach script should be idempotent if the volume is already mapped. If the requested volume is already mapped, then the script should just return to its stdout the path which is already mapped to.</p>
<p>In case the storage technology supports userspace access to volumes as well, e.g. the QEMU Hypervisor can see an RBD volume using its embedded driver for the RBD protocol, then the provider can return extra lines denoting the available userspace access URIs per hypervisor. The URI should be in the following format: &lt;hypervisor&gt;:&lt;uri&gt;. For example, a RADOS provider should return kvm:rbd:&lt;pool&gt;/&lt;volume name&gt; in the second line of stdout after the local block device path (e.g. /dev/rbd1).</p>
<p>So, if the access disk parameter is userspace for the ext disk template, then the QEMU command will end up having file=&lt;URI&gt; in the -drive option.</p>
<p>In case the storage technology supports <i>only</i> userspace access to volumes, then the first line of stdout should be an empty line, denoting that a local block device is not available. If neither a block device nor a URI is returned, then Ganeti will complain.</p> <h3>detach</h3>
<p>This command is used in order to unmap an already mapped volume from the host node. Detach undoes everything attach did. This is done by unmapping the requested volume from the block device it is mapped to.</p>
<p>The VOL_NAME variable denotes the volume to be unmapped.</p>
<p>detach doesn't affect the volume itself. It just unmaps it from the host node. The volume continues to exist inside the external storage. It's just not accessible by the node anymore. This script doesn't return anything to its stdout.</p>
<p>The detach script should be idempotent if the volume is already unmapped. If the volume is not mapped, the script doesn't perform any action at all.</p>
<p>The script returns 0 on success.</p> <h3>remove</h3>
<p>This command is used to remove an existing volume from the external storage. The volume is permanently removed from inside the external storage along with all its data.</p>
<p>The VOL_NAME variable denotes the volume to be removed.</p>
<p>The script returns 0 on success.</p> <h3>grow</h3>
<p>This command is used to grow an existing volume of the external storage.</p>
<p>The VOL_NAME variable denotes the volume to grow.</p>
<p>The VOL_SIZE variable denotes the current volume's size (in mebibytes). The VOL_NEW_SIZE variable denotes the final size after the volume has been grown (in mebibytes).</p>
<p>The amount of grow can be easily calculated by the script and is:</p>
<p>grow_amount = VOL_NEW_SIZE - VOL_SIZE (in mebibytes)</p>
<p>Ganeti ensures that: VOL_NEW_SIZE &gt; VOL_SIZE</p>
<p>If the script returns successfully, then the volume inside the external storage will have a new size of VOL_NEW_SIZE. This isn't immediately reflected to the instance's disk. See gnt-instance grow for more details on when the running instance becomes aware of its grown disk.</p>
<p>The script returns 0 on success.</p> <h3>setinfo</h3>
<p>This script is used to add metadata to an existing volume. It is helpful when we need to keep an external, Ganeti-independent mapping between instances and volumes; primarily for recovery reasons. This is provider specific and the author of the provider chooses whether/how to implement this. You can just exit with 0, if you do not want to implement this feature, without harming the overall functionality of the provider.</p>
<p>The VOL_METADATA variable contains the metadata of the volume.</p>
<p>Currently, Ganeti sets this value to originstname+X where X is the instance's name.</p>
<p>The script returns 0 on success.</p> <h3>verify</h3>
<p>The <i>verify</i> script is used to verify consistency of the external parameters (ext-params) (see below). The command should take one or more arguments denoting what checks should be performed, and return a proper exit code depending on whether the validation failed or succeeded.</p>
<p>Currently, the script is not invoked by Ganeti, but should be present for future use and consistency with gnt-os-interface's verify script.</p>
<p>The script should return 0 on success.</p> <h3>snapshot</h3>
<p>The <i>snapshot</i> script is used to take a snapshot of the given volume.</p>
<p>The VOL_SNAPSHOT_NAME and VOL_SNAPSHOT_SIZE variables contain the name and size of the snapshot we are about to create.</p>
<p>Currently this operation is used only during gnt-backup export and Ganeti sets those values to VOL_NAME.snap and VOL_SIZE respectively (see above).</p>
<p>The script returns 0 on success.</p>
<p>Please note that this script is optional and not all providers should implement it. Of course if it is not present, instance backup export will not be supported for the given provider.</p> <h3>open</h3>
<p>The <i>open</i> script is used to open the given volume.</p>
<p>This makes the volume ready for I/O.</p>
<p>The VOL_OPEN_EXCLUSIVE variable denotes whether the volume will be opened for exclusive access or not. It is True by default and False (denoting shared access) during migration.</p>
<p>The script returns 0 on success.</p>
<p>Please note that this script is optional and not all providers should implement it.</p> <h3>close</h3>
<p>The <i>close</i> script is used to close the given volume.</p>
<p>This disables I/O on the volume.</p>
<p>The script returns 0 on success.</p>
<p>Please note that this script is optional and not all providers should implement it.</p> <h2>TEXT FILES</h2> <h3>parameters.list</h3>
<p>This file declares the parameters supported by the ExtStorage provider, one parameter per line, with name and description (space and/or tab separated). For example:</p>
<dl> 
 
<dd> <pre>fromsnap Snapshot name to create the volume from
nas_ip The IP of the NAS appliance
    </pre> </dd>
</dl>
<p>The parameters can then be used during instance add as follows:</p>
<dl> 
 
<dd> <pre># gnt-instance add --disk=0:fromsnap=&quot;file_name&quot;,nas_ip=&quot;1.2.3.4&quot; ...
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>In the following examples we assume that you have already installed successfully two ExtStorage providers: pvdr1 and pvdr2</p>
<p>Add a new instance with a 10G first disk provided by pvdr1 and a 20G second disk provided by pvdr2:</p>
<dl> 
 
<dd> <pre># gnt-instance add -t ext --disk=0:size=10G,provider=pvdr1
                          --disk=1:size=20G,provider=pvdr2
    </pre> </dd>
</dl>
<p>Add a new instance with a 5G first disk provided by provider pvdr1 and also pass the prm1, prm2 parameters to the provider, with the corresponding values val1, val2:</p>
<dl> 
 
<dd> <pre># gnt-instance add -t ext
                   --disk=0:size=5G,provider=pvdr1,prm1=val1,prm2=val2
    </pre> </dd>
</dl>
<p>Modify an existing instance of disk type ext by adding a new 30G disk provided by provider pvdr2:</p>
<dl> 
 
<dd> <pre># gnt-instance modify --disk 1:add,size=30G,provider=pvdr2 &lt;instance&gt;
    </pre> </dd>
</dl>
<p>Modify an existing instance of disk type ext by adding 2 new disks, of different providers, passing one parameter for the first one:</p>
<dl> 
 
<dd> <pre># gnt-instance modify --disk 2:add,size=3G,provider=pvdr1,prm1=val1
                      --disk 3:add,size=5G,provider=pvdr2
                      &lt;instance&gt;
    </pre> </dd>
</dl> <h2>NOTES</h2> <h3>Backwards compatibility</h3>
<p>The ExtStorage Interface was introduced in Ganeti 2.7. Ganeti 2.7 and up is compatible with the ExtStorage Interface.</p> <h3>Common behaviour</h3>
<p>All the scripts should display an usage message when called with a wrong number of arguments or when the first argument is -h or --help.</p> <h2>REPORTING BUGS</h2>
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
