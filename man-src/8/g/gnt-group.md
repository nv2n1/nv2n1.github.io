---
title: "gnt-group(8)"
name: "gnt-group"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-group/"
description: "gnt-group – Ganeti node-group administration"
---

<p>gnt-group - Ganeti node-group administration</p> <h2>Synopsis</h2>
<pre><code>gnt-group {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-group</b> command is used for node group administration in the Ganeti system.</p> <h2>COMMANDS</h2> <h3>ADD</h3>
<p><b>add</b> [--submit] [--print-jobid]</p>
<p>[--node-parameters=*NDPARAMS*]</p>
<p>[--alloc-policy=*POLICY*]</p>
<p>[{-D|--disk-parameters} <i>disk-template</i>:*disk-param*=*value*[,*disk-param*=*value*...]]</p>
<p>[--ipolicy-bounds-specs <i>bound_ispecs</i>]</p>
<p>[--ipolicy-disk-templates <i>template</i> [,*template*...]]</p>
<p>[--ipolicy-spindle-ratio <i>ratio</i>]</p>
<p>[--ipolicy-vcpu-ratio <i>ratio</i>]</p>
<p>[--disk-state <i>diskstate</i>]</p>
<p>[--hypervisor-state <i>hvstate</i>]</p>
<p>{<i>group-name</i>}</p>
<p>Creates a new group with the given name. The node group will be initially empty; to add nodes to it, use gnt-group assign-nodes.</p>
<p>The --node-parameters option allows you to set default node parameters for nodes in the group. Please see <b>ganeti</b>(7) for more information about supported key=value pairs and their corresponding options.</p>
<p>The --alloc-policy option allows you to set an allocation policy for the group at creation time. Possible values are:</p>
<dl> 
<dt>unallocable</dt> 
<dd>nodes in the group should not be candidates for instance allocation, and the operation (e.g., instance creation) should fail if only groups in this state could be found to satisfy the requirements.</dd> 
<dt>last_resort</dt> 
<dd>nodes in the group should not be used for instance allocations, unless this would be the only way to have the operation succeed.</dd> 
<dt>preferred</dt> 
<dd>nodes in the group can be used freely for allocation of instances (this is the default). Note that prioritization among groups in this state will be deferred to the iallocator plugin that's being used.</dd>
</dl>
<p>The -D (--disk-parameters) option allows you to set the disk parameters for the node group; please see the section about <b>gnt-cluster add</b> in <b>gnt-cluster</b>(8) for more information about disk parameters</p>
<p>The --ipolicy-... options specify instance policies on the node group, and are documented in the <b>gnt-cluster</b>(8) man page.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>ASSIGN-NODES</h3>
<p><b>assign-nodes</b></p>
<p>[--force] [--submit] [--print-jobid]</p>
<p>{<i>group-name</i>} {<i>node-name</i>...}</p>
<p>Assigns one or more nodes to the specified group, moving them from their original group (or groups).</p>
<p>By default, this command will refuse to proceed if the move would split between groups any instance that was not previously split (a split instance is an instance with a mirrored disk template, e.g. DRBD, that has the primary and secondary nodes in different node groups). You can force the operation with --force.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>MODIFY</h3>
<p><b>modify</b> [--submit] [--print-jobid]</p>
<p>[--node-parameters=*NDPARAMS*]</p>
<p>[--alloc-policy=*POLICY*]</p>
<p>[--hypervisor-state <i>hvstate</i>]</p>
<p>[{-D|--disk-parameters} <i>disk-template</i>:*disk-param*=*value*[,*disk-param*=*value*...]]</p>
<p>[--disk-state <i>diskstate</i>]</p>
<p>[--ipolicy-bounds-specs <i>bound_ispecs</i>]</p>
<p>[--ipolicy-disk-templates <i>template</i> [,*template*...]]</p>
<p>[--ipolicy-spindle-ratio <i>ratio</i>]</p>
<p>[--ipolicy-vcpu-ratio <i>ratio</i>]</p>
<p>{<i>group</i>}</p>
<p>Modifies some parameters from the node group.</p>
<p>The --node-parameters and --alloc-policy options are documented in the <b>add</b> command above. --hypervisor-state as well as --disk-state are documented in detail in <b>ganeti</b>(7).</p>
<p>The --node-parameters, --alloc-policy, -D (--disk-parameters) options are documented in the <b>add</b> command above.</p>
<p>The --ipolicy-... options specify instance policies on the node group, and are documented in the <b>gnt-cluster</b>(8) man page.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>REMOVE</h3>
<p><b>remove</b> [--submit] [--print-jobid] {<i>group</i>}</p>
<p>Deletes the indicated node group, which must be empty. There must always be at least one group, so the last group cannot be removed.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>LIST</h3>
<p><b>list</b> [--no-headers] [--separator=*SEPARATOR*] [-v]</p>
<p>[-o <i>[+]FIELD,...</i>] [--filter] [<i>group-name</i>...]</p>
<p>Lists all existing node groups in the cluster.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o option takes a comma-separated list of output fields. If the value of the option starts with the character +, the new fields will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>The available fields and their meaning are:</p>
<dl> 
<dt>alloc_policy</dt> 
<dd>Allocation policy for group</dd> 
<dt>ctime</dt> 
<dd>Creation timestamp</dd> 
<dt>custom_diskparams</dt> 
<dd>Custom disk parameters</dd> 
<dt>custom_ipolicy</dt> 
<dd>Custom instance policy limitations</dd> 
<dt>custom_ndparams</dt> 
<dd>Custom node parameters</dd> 
<dt>diskparams</dt> 
<dd>Disk parameters (merged)</dd> 
<dt>ipolicy</dt> 
<dd>Instance policy limitations (merged)</dd> 
<dt>mtime</dt> 
<dd>Modification timestamp</dd> 
<dt>name</dt> 
<dd>Group name</dd> 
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
<dd>Node parameters</dd> 
<dt>node_cnt</dt> 
<dd>Number of nodes</dd> 
<dt>node_list</dt> 
<dd>List of nodes</dd> 
<dt>pinst_cnt</dt> 
<dd>Number of primary instances</dd> 
<dt>pinst_list</dt> 
<dd>List of primary instances</dd> 
<dt>serial_no</dt> 
<dd>Group object serial number, incremented on each modification</dd> 
<dt>tags</dt> 
<dd>Tags</dd> 
<dt>uuid</dt> 
<dd>Group UUID</dd>
</dl>
<p>If exactly one argument is given and it appears to be a query filter (see <b>ganeti</b>(7)), the query result is filtered accordingly. For ambiguous cases (e.g. a single field name as a filter) the --filter (-F) option forces the argument to be treated as a filter.</p>
<p>If no group names are given, then all groups are included. Otherwise, only the named groups will be listed.</p> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>List available fields for node groups.</p> <h3>RENAME</h3>
<p><b>rename</b> [--submit] [--print-jobid] {<i>oldname</i>} {<i>newname</i>}</p>
<p>Renames a given group from <i>oldname</i> to <i>newname</i>.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p> <h3>EVACUATE</h3>
<p><b>evacuate</b> [--submit] [--print-jobid] [--sequential] [--force-failover]</p>
<p>[--iallocator <i>name</i>] [--to <i>group</i>...] {<i>source-group</i>}</p>
<p>This command will move all instances out of the given node group. Instances are placed in a new group by an iallocator, either given on the command line or as a cluster default.</p>
<p>If no specific destination groups are specified using --to, all groups except the evacuated group are considered.</p>
<p>The moves of the individual instances are handled as separate jobs to allow for maximal parallelism. If the --sequential option is given, the moves of the individual instances will be executed sequentially. This can be useful if the link between the groups is vulnerable to congestion. If the --force-failover option is given, no migrations will be made. This might be necessary if the group being evacuated is too different from the other groups in the cluster.</p>
<p>See <b>ganeti</b>(7) for a description of --submit and other common options.</p>
<p>Example:</p>
<dl> 
 
<dd> <pre># gnt-group evacuate -I hail --to rack4 rack1
    </pre> </dd>
</dl> <h3>Tags</h3> <h3>ADD-TAGS</h3>
<p><b>add-tags</b> [--from <i>file</i>] {<i>group</i>} {<i>tag</i>...}</p>
<p>Add tags to the given node group. If any of the tags contains invalid characters, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, both sources will be used). A file name of - will be interpreted as stdin.</p> <h3>LIST-TAGS</h3>
<p><b>list-tags</b> {<i>group</i>}</p>
<p>List the tags of the given node group.</p> <h3>REMOVE-TAGS</h3>
<p><b>remove-tags</b> [--from <i>file</i>] {<i>group</i>} {<i>tag</i>...}</p>
<p>Remove tags from the given node group. If any of the tags are not existing on the node, the entire operation will abort.</p>
<p>If the --from option is given, the list of tags to be removed will be extended with the contents of that file (each line becomes a tag). In this case, there is not need to pass tags on the command line (if you do, tags from both sources will be removed). A file name of - will be interpreted as stdin.</p> <h3>INFO</h3>
<p><b>info</b> [<i>group</i>...]</p>
<p>Shows config information for all (or given) groups.</p> <h3>SHOW-ISPECS-CMD</h3>
<p><b>show-ispecs-cmd</b> [--include-defaults] [<i>group</i>...]</p>
<p>Shows the command line that can be used to recreate the given groups (or all groups, if none is given) with the same options relative to specs in the instance policies.</p>
<p>If --include-defaults is specified, include also the default values (i.e. the cluster-level settings), and not only the configuration items that a group overrides.</p> <h2>REPORTING BUGS</h2>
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
