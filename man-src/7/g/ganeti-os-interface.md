---
title: "ganeti-os-interface(7)"
name: "ganeti-os-interface"
section: "7"
letter: "g"
url: "/docs/linux/man/7-ganeti-os-interface/"
description: "ganeti-os-interface – Specifications for guest OS types"
---

<p>ganeti-os-interface - Specifications for guest OS types</p> <h2>DESCRIPTION</h2>
<p>The method of supporting guest operating systems in Ganeti is to have, for each guest OS type, a directory containing a number of required files. This directory must be present across all nodes (Ganeti doesn't replicate it) in order for the OS to be usable by Ganeti.</p> <h2>REFERENCE</h2>
<p>There are eight required files: <i>create</i>, <i>import</i>, <i>export</i>, <i>rename</i>, <i>verify</i> (executables), <i>ganeti_api_version</i>, <i>variants.list</i> and <i>parameters.list</i> (text files).</p> <h3>Common environment</h3>
<p>All commands will get their input via environment variables. A common set of variables will be exported for all commands, and some of them might have extra ones. Note that all counts are zero-based.</p>
<p>Since Ganeti version 2.5, the environment will be cleaned up before being passed to scripts, therefore they will not inherit the environment in with which the ganeti node daemon was started. If you depend on any environment variables (non-Ganeti), then you will need to define or source them appropriately.</p>
<dl> 
<dt>OS_API_VERSION</dt> 
<dd>The OS API version that the rest of the environment conforms to.</dd> 
<dt>INSTANCE_NAME</dt> 
<dd>The instance name the script should operate on.</dd> 
<dt>INSTANCE_OS, OS_NAME</dt> 
<dd>Both names point to the name of the instance's OS as Ganeti knows it. This can simplify the OS scripts by providing the same scripts under multiple names, and then the scripts can use this name to alter their behaviour.</dd>
</dl> <p>With OS API 15 changing the script behavior based on this variable is deprecated: OS_VARIANT should be used instead (see below).</p> <dl> 
<dt>OS_VARIANT</dt> 
<dd>The variant of the OS which should be installed. Each OS must support all variants listed under its variants.list file, and may support more. Any more supported variants should be properly documented in the per-OS documentation.</dd> 
<dt>HYPERVISOR</dt> 
<dd>The hypervisor of this instance.</dd> 
<dt>DISK_COUNT</dt> 
<dd>The number of disks the instance has. The actual disk definitions are in a set of additional variables. The instance's disk will be numbered from 0 to this value minus one.</dd> 
<dt>DISK_%N_PATH</dt> 
<dd>The path to the storage for disk N of the instance. This might be either a block device or a regular file, in which case the OS scripts should use losetup (if they need to mount it). E.g. the first disk of the instance might be exported as DISK_0_PATH=/dev/drbd0. If the disk is only accessible via a userspace URI, this not be set.</dd> 
<dt>DISK_%N_SIZE</dt> 
<dd>The configured size of disk N in mebibytes (available since Ganeti 3.0).</dd> 
<dt>DISK_%N_URI</dt> 
<dd>The userspace URI to the storage for disk N of the instance, if configured.</dd> 
<dt>DISK_%N_ACCESS</dt> 
<dd>This is how the hypervisor will export the instance disks: either read-write (rw) or read-only (ro).</dd> 
<dt>DISK_%N_UUID</dt> 
<dd>The uuid associated with the N-th disk of the instance.</dd> 
<dt>DISK_%N_NAME</dt> 
<dd>(Optional) The name, if any, associated with the N-th disk of the instance.</dd> 
<dt>DISK_%N_FRONTEND_TYPE</dt> 
<dd>(Optional) If applicable to the current hypervisor type: the type of the device exported by the hypervisor. For example, the Xen HVM hypervisor can export disks as either paravirtual or ioemu.</dd> 
<dt>DISK_%N_BACKEND_TYPE</dt> 
<dd>How files are visible on the node side. This can be either block (when using block devices) or file:type, where type is either loop, blktap or blktap2, depending on how the hypervisor will be configured. Note that not all backend types apply to all hypervisors.</dd> 
<dt>NIC_COUNT</dt> 
<dd>Similar to the DISK_COUNT, this represents the number of NICs of the instance.</dd> 
<dt>NIC_%N_MAC</dt> 
<dd>The MAC address associated with this interface.</dd> 
<dt>NIC_%N_UUID</dt> 
<dd>The uuid associated with the N-th NIC of the instance.</dd> 
<dt>NIC_%N_NAME</dt> 
<dd>(Optional) The name, if any, associated with the N-th NIC of the instance.</dd> 
<dt>NIC_%N_IP</dt> 
<dd>The IP address, if any, associated with the N-th NIC of the instance.</dd> 
<dt>NIC_%N_MODE</dt> 
<dd>The NIC mode, routed, bridged or openvswitch</dd> 
<dt>NIC_%N_BRIDGE</dt> 
<dd>The bridge to which this NIC will be attached. This variable is defined only when the NIC is in bridged mode.</dd> 
<dt>NIC_%N_LINK</dt> 
<dd>In bridged or openvswitch mode, this is the interface to which the NIC will be attached (same as NIC_%N_BRIDGE for bridged). In routed mode it is the routing table which will be used by the hypervisor to insert the appropriate routes.</dd> 
<dt>NIC_%N_FRONTEND_TYPE</dt> 
<dd>(Optional) If applicable, the type of the exported NIC to the instance, this can be one of: rtl8139, ne2k_pci, ne2k_isa, paravirtual.</dd> 
<dt>NIC_%d_NETWORK_NAME</dt> 
<dd>(Optional) If a NIC network is specified, the network's name.</dd> 
<dt>NIC_%d_NETWORK_UUID</dt> 
<dd>(Optional) If a NIC network is specified, the network's uuid.</dd> 
<dt>NIC_%d_NETWORK_FAMILY</dt> 
<dd>(Optional) If a NIC network is specified, the network's family.</dd> 
<dt>NIC_%d_NETWORK_SUBNET</dt> 
<dd>(Optional) If a NIC network is specified, the network's IPv4 subnet.</dd> 
<dt>NIC_%d_NETWORK_GATEWAY</dt> 
<dd>(Optional) If a NIC network is specified, the network's IPv4 gateway.</dd> 
<dt>NIC_%d_NETWORK_SUBNET6</dt> 
<dd>(Optional) If a NIC network is specified, the network's IPv6 subnet.</dd> 
<dt>NIC_%d_NETWORK_GATEWAY6</dt> 
<dd>(Optional) If a NIC network is specified, the network's IPv6 gateway.</dd> 
<dt>NIC_%d_NETWORK_MAC_PREFIX</dt> 
<dd>(Optional) If a NIC network is specified, the network's mac prefix.</dd> 
<dt>NIC_%d_NETWORK_TAGS</dt> 
<dd>(Optional) If a NIC network is specified, the network's tags, space separated.</dd> 
<dt>OSP_*name*</dt> 
<dd>Each OS parameter (see below) will be exported in its own variable, prefixed with OSP_, and upper-cased. For example, a dhcp parameter will be exported as OSP_DHCP.</dd> 
<dt>DEBUG_LEVEL</dt> 
<dd>If non-zero, this should cause the OS script to generate verbose logs of its execution, for troubleshooting purposes. Currently only 0 and 1 are valid values.</dd>
</dl> <h2>EXECUTABLE SCRIPTS</h2> <h3>create</h3>
<p>The <b>create</b> command is used for creating a new instance from scratch. It has no additional environment variables beside the common ones.</p>
<p>The INSTANCE_NAME variable denotes the name of the instance, which is guaranteed to resolve to an IP address. The create script should configure the instance according to this name. It can configure the IP statically or not, depending on the deployment environment.</p>
<p>The INSTANCE_REINSTALL variable is set to 1 when this create request is reinstalling an existing instance, rather than creating a new one. This can be used, for example, to preserve some data in the old instance in an OS-specific way.</p> <h3>export</h3>
<p>This command is used in order to make a backup of a given disk of the instance. The command should write to stdout a dump of the given block device. The output of this program will be passed during restore to the <b>import</b> command.</p>
<p>The specific disk to backup is denoted by four additional environment variables:</p>
<dl> 
<dt>EXPORT_INDEX</dt> 
<dd>The index in the instance disks structure (and could be used for example to skip the second disk if not needed for backup).</dd> 
<dt>EXPORT_DISK_PATH</dt> 
<dd>Alias for DISK_N_PATH. It is duplicated here for easier usage by shell scripts (rather than parse the DISK_... variables).</dd> 
<dt>EXPORT_DISK_URI</dt> 
<dd>Alias for DISK_N_URI, analagous to EXPORT_DISK_PATH.</dd> 
<dt>EXPORT_DEVICE</dt> 
<dd>Historical alias for EXPORT_DISK_PATH.</dd>
</dl>
<p>To provide the user with an estimate on how long the export will take, a predicted size can be written to the file descriptor passed in the variable EXP_SIZE_FD. The value is in bytes and must be terminated by a newline character (\n). Older versions of Ganeti don't support this feature, hence the variable should be checked before use. Example:</p>
<dl> 
 
<dd> <pre>if test -n &quot;$EXP_SIZE_FD&quot;; then
  blockdev --getsize64 $blockdev &gt;&amp;$EXP_SIZE_FD
fi
    </pre> </dd>
</dl> <h3>import</h3>
<p>The <b>import</b> command is used for restoring an instance from a backup as done by <b>export</b>. The arguments are the similar to those passed to <b>export</b>, whose output will be provided on stdin.</p>
<p>The difference in variables is that the current disk is denoted by IMPORT_DISK_PATH, IMPORT_DISK_URI, IMPORT_DEVICE and IMPORT_INDEX (instead of EXPORT_...).</p> <h3>rename</h3>
<p>This command is used in order to perform a rename at the instance OS level, after the instance has been renamed in Ganeti. The command should do whatever steps are required to ensure that the instance is updated to use the new name, if the operating system supports it.</p>
<p>Note that it is acceptable for the rename script to do nothing at all, however be warned that in this case, there will be a desynchronization between what gnt-instance list shows you and the actual hostname of the instance.</p>
<p>The script will be passed one additional environment variable called OLD_INSTANCE_NAME which holds the old instance name. The INSTANCE_NAME variable holds the new instance name.</p>
<p>A very simple rename script should at least change the hostname and IP address of the instance, leaving the administrator to update the other services.</p> <h3>verify</h3>
<p>The <i>verify</i> script is used to verify consistency of the OS parameters (see below). The command should take one or more arguments denoting what checks should be performed, and return a proper exit code depending on whether the validation failed or succeeded.</p>
<p>Currently (API version 20), only one parameter is supported: parameters. This should validate the OSP_ variables from the environment, and output diagnostic messages in case the validation fails.</p>
<p>For the dhcp parameter given as example above, a verification script could be:</p>
<dl> 
 
<dd> <pre><i>#!/bin/sh</i>
<b>case</b> $OSP_DHCP <b>in</b>
  &quot;&quot;<b>|</b>yes<b>|</b>no<b>)</b>
      <b>;;</b>
  *<b>)</b>
    echo &quot;Invalid value '$OSP_DHCP' for the dhcp parameter&quot; 1&gt;&amp;2
    exit 1<b>;</b>
    <b>;;</b>
<b>esac</b>
exit 0
    </pre> </dd>
</dl> <h2>TEXT FILES</h2> <h3>ganeti_api_version</h3>
<p>The ganeti_api_version file is a plain text file containing the version(s) of the guest OS API that this OS definition complies with, one per line. The version documented by this man page is 20, so this file must contain the number 20 followed by a newline if only this version is supported. A script compatible with more than one Ganeti version should contain the most recent version first (i.e. 20), followed by the old version(s) (in this case 15 and/or 10).</p> <h3>variants.list</h3>
<p>variants.list is a plain text file containing all the declared supported variants for this OS, one per line. If this file is missing or empty, then the OS won't be considered to support variants.</p>
<p>Empty lines and lines starting with a hash (#) are ignored.</p> <h3>parameters.list</h3>
<p>This file declares the parameters supported by the OS, one parameter per line, with name and description (space and/or tab separated). For example:</p>
<dl> 
 
<dd> <pre>dhcp Whether to enable (yes) or disable (no) dhcp
root_size The size of the root partition, in GiB
    </pre> </dd>
</dl>
<p>The parameters can then be used in instance add or modification, as follows:</p>
<dl> 
 
<dd> <pre># gnt-instance add -O dhcp=no,root_size=8 ...
    </pre> </dd>
</dl> <h2>NOTES</h2> <h3>Backwards compatibility</h3>
<p>Ganeti 2.3 and up is compatible with API versions 10, 15 and 20. The OS parameters and related scripts (verify) are only supported in version 20. The variants functionality (variants.list, and OS_VARIANT env. var) are supported/present only in version 15 and up.</p> <h3>Common behaviour</h3>
<p>All the scripts should display an usage message when called with a wrong number of arguments or when the first argument is -h or --help.</p> <h3>Upgrading from old versions</h3> <h3>Version 15 to 20</h3>
<p>The parameters.list file and verify script have been added. For no parameters, an empty parameters file and an empty verify script which returns success can be used.</p> <h3>Version 10 to 15</h3>
<p>The variants.list file has been added, so OSes should support at least one variant, declaring it in that file and must be prepared to parse the OS_VARIANT environment variable. OSes are free to support more variants than just the declared ones. Note that this file is optional; without it, the variants functionality is disabled.</p> <h3>Version 5 to 10</h3>
<p>The method for passing data has changed from command line options to environment variables, so scripts should be modified to use these. For an example of how this can be done in a way compatible with both versions, feel free to look at the debootstrap instance's common.sh auxiliary script.</p>
<p>Also, instances can have now a variable number of disks, not only two, and a variable number of NICs (instead of fixed one), so the scripts should deal with this. The biggest change is in the import/export, which are called once per disk, instead of once per instance.</p> <h3>Version 4 to 5</h3>
<p>The rename script has been added. If you don't want to do any changes on the instances after a rename, you can migrate the OS definition to version 5 by creating the rename script simply as:</p>
<dl> 
 
<dd> <pre><i>#!/bin/sh</i>
exit 0
    </pre> </dd>
</dl>
<p>Note that the script must be executable.</p> <h2>REPORTING BUGS</h2>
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
