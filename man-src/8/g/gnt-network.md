---
title: "gnt-network(8)"
name: "gnt-network"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-network/"
description: "gnt-network – Ganeti network administration"
---

<p>gnt-network - Ganeti network administration</p> <h2>Synopsis</h2>
<pre><code>gnt-network {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-network</b> command is used for network definition and administration in the Ganeti system. Each instance NIC can be connected to a network via the network NIC parameter. See <b>gnt-instance</b>(8) for more details.</p> <h2>BUGS</h2>
<p>The hail iallocator hasn't been updated to take networks into account in Ganeti 2.7. The only way to guarantee that it works correctly is having your networks connected to all nodegroups. This will be fixed in a future version.</p> <h2>COMMANDS</h2> <h3>ADD</h3>
<p><b>add</b></p>
<p>--network=*network*</p>
<p>[--gateway=*gateway*]</p>
<p>[--add-reserved-ips=*reserved-ips*]</p>
<p>[--network6=*network6*]</p>
<p>[--gateway6=*gateway6*]</p>
<p>[--mac-prefix=*macprefix*]</p>
<p>[--submit] [--print-jobid]</p>
<p>[--no-conflicts-check]</p>
<p>{<i>network-name</i>}</p>
<p>Creates a new network with the given name. The network will be unused initially. To connect it to a node group, use gnt-network connect. --network option is mandatory. All other are optional.</p>
<p>The --network option allows you to specify the network in a CIDR notation.</p>
<p>The --gateway option allows you to specify the default gateway for this network.</p>
<p>IPv6 semantics can be assigned to the network via the --network6 and --gateway6 options. IP pool is meaningless for IPV6 so those two values can be used for EUI64 generation from a NIC's MAC address.</p>
<p>The --no-conflicts-check option can be used to skip the check for conflicting IP addresses.</p>
<p>Note that a when connecting a network to a node group (see below) you can specify also the NIC mode and link that will be used by instances on that group to physically connect to this network. This allows the system to work even if the parameters (eg. the VLAN number) change between groups.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>MODIFY</h3>
<p><b>modify</b></p>
<p>[--gateway=*gateway*]</p>
<p>[--add-reserved-ips=*reserved-ips*]</p>
<p>[--remove-reserved-ips=*reserved-ips*]</p>
<p>[--network6=*network6*]</p>
<p>[--gateway6=*gateway6*]</p>
<p>[--mac-prefix=*macprefix*]</p>
<p>[--submit] [--print-jobid]</p>
<p>{<i>network</i>}</p>
<p>Modifies parameters from the network.</p>
<p>Unable to modify network (IP address range). Create a new network if you want to do so. All other options are documented in the <b>add</b> command above.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>REMOVE</h3>
<p><b>remove</b> [--submit] [--print-jobid] {<i>network</i>}</p>
<p>Deletes the indicated network, which must be not connected to any node group.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>LIST</h3>
<p><b>list</b> [--no-headers] [--separator=*separator*] [-v]</p>
<p>[-o <i>[+]field,...</i>] [network-name...]</p>
<p>Lists all existing networks in the cluster. If no group names are given, then all groups are included. Otherwise, only the named groups will be listed.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o option takes a comma-separated list of output fields. If the value of the option starts with the character +, the new fields will be added to the default list. This allows to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>The available fields and their meaning are:</p>
<dl> 
<dt>ctime</dt> 
<dd>Creation timestamp</dd> 
<dt>external_reservations</dt> 
<dd>External reservations</dd> 
<dt>free_count</dt> 
<dd>Number of available addresses</dd> 
<dt>gateway</dt> 
<dd>IPv4 gateway</dd> 
<dt>gateway6</dt> 
<dd>IPv6 gateway</dd> 
<dt>group_cnt</dt> 
<dd>Number of nodegroups</dd> 
<dt>group_list</dt> 
<dd>List of nodegroups (group name, NIC mode, NIC link)</dd> 
<dt>inst_cnt</dt> 
<dd>Number of instances</dd> 
<dt>inst_list</dt> 
<dd>List of instances</dd> 
<dt>mac_prefix</dt> 
<dd>MAC address prefix</dd> 
<dt>map</dt> 
<dd>Actual mapping</dd> 
<dt>mtime</dt> 
<dd>Modification timestamp</dd> 
<dt>name</dt> 
<dd>Name</dd> 
<dt>network</dt> 
<dd>IPv4 subnet</dd> 
<dt>network6</dt> 
<dd>IPv6 subnet</dd> 
<dt>reserved_count</dt> 
<dd>Number of reserved addresses</dd> 
<dt>serial_no</dt> 
<dd>Network object serial number, incremented on each modification</dd> 
<dt>tags</dt> 
<dd>Tags</dd> 
<dt>uuid</dt> 
<dd>Network UUID</dd>
</dl> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>List available fields for networks.</p> <h3>RENAME</h3>
<p><b>rename</b> [--submit] [--print-jobid] {<i>oldname</i>} {<i>newname</i>}</p>
<p>Renames a given network from <i>oldname</i> to <i>newname</i>.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>INFO</h3>
<p><b>info</b> [network...]</p>
<p>Displays information about a given network.</p> <h3>CONNECT</h3>
<p><b>connect</b></p>
<p>[--no-conflicts-check]</p>
<p>[{-N|--nic-parameters} <i>nic-param</i>=*value*[,*nic-param*=*value*...]]</p>
<p>{<i>network</i>} [<i>groups</i>...]</p>
<p>Connect a network to given node groups (all if not specified) with the network parameters defined via the --nic-parameters option. Every network interface will inherit those parameters if assigned to a network.</p>
<p>The --no-conflicts-check option can be used to skip the check for conflicting IP addresses.</p>
<p>Passing <i>mode</i> and <i>link</i> as positional arguments along with <i>network</i> and <i>groups</i> is deprecated and not supported any more.</p> <h3>DISCONNECT</h3>
<p><b>disconnect</b> {<i>network</i>} [<i>groups</i>...]</p>
<p>Disconnect a network from given node groups (all if not specified). This is possible only if no instance is using the network.</p> <h3>Tags</h3> <h3>ADD-TAGS</h3>
<p><b>add-tags</b> [--from <i>file</i>] {<i>network</i>} {<i>tag</i>...}</p>
<p>Add tags to the given network. If any of the tags contains invalid characters, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, both sources will be used). A file name of - will be interpreted as stdin.</p> <h3>LIST-TAGS</h3>
<p><b>list-tags</b> {<i>network</i>}</p>
<p>List the tags of the given network.</p> <h3>REMOVE-TAGS</h3>
<p><b>remove-tags</b> [--from <i>file</i>] {<i>network</i>} {<i>tag</i>...}</p>
<p>Remove tags from the given network. If any of the tags are not existing on the network, the entire operation will abort.</p>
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
