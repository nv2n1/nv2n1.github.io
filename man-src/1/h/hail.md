---
title: "hail(1)"
name: "hail"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hail/"
description: "hail – Ganeti IAllocator plugin"
---

<p>hail – Ganeti IAllocator plugin</p> <h2>SYNOPSIS</h2>
<p>hail [ -t file | --simulate spec ] [options...] input-file</p><p>hail --version</p><h2>DESCRIPTION</h2>
<p>hail is a Ganeti IAllocator plugin that implements the instance placement and movement using the same algorithm as <b>hbal</b>(1).</p>
<p>The program takes input via a JSON-file containing current cluster state and the request details, and output (on stdout) a JSON-formatted response. In case of critical failures, the error message is printed on stderr and the exit code is changed to show failure.</p>
<p>If the input file name is - (a single minus sign), then the request data will be read from <i>stdin</i>.</p>
<p>Apart from input data, hail collects data over the network from all MonDs with the --mond option. Currently it uses only data produced by the CPUload collector.</p> <h3>ALGORITHM</h3>
<p>On regular node groups, the program uses a simplified version of the hbal algorithm; for allocation on node groups with exclusive storage see below.</p>
<p>For single-node allocations (non-mirrored instances), again we select the node which, when chosen as the primary node, gives the best score.</p>
<p>For dual-node allocations (mirrored instances), we chose the best pair; this is the only choice where the algorithm is non-trivial with regard to cluster size.</p>
<p>For relocations, we try to change the secondary node of the instance to all the valid other nodes; the node which results in the best cluster score is chosen.</p>
<p>For node changes (<i>change-node</i> mode), we currently support DRBD instances only, and all three modes (primary changes, secondary changes and all node changes).</p>
<p>For group moves (<i>change-group</i> mode), again only DRBD is supported, and we compute the correct sequence that will result in a group change; job failure mid-way will result in a split instance. The choice of node(s) on the target group is based on the group score, and the choice of group is based on the same algorithm as allocations (group with lowest score after placement).</p>
<p>The deprecated <i>multi-evacuate</i> modes is no longer supported.</p>
<p>In all cases, the cluster (or group) scoring is identical to the hbal algorithm.</p>
<p>For allocation on node groups with exclusive storage, the lost-allocations metrics is used instead to determine which node to allocate an instance on. For a node the allocation vector is the vector of, for each instance policy interval in decreasing order, the number of instances minimally compliant with that interval that still can be placed on that node. The lost-allocations vector for an instance on a node is the difference of the allocation vectors for that node before and after placing the instance on that node. The lost-allocations metrics is the lost allocation vector followed by the remaining disk space on the chosen node, all compared lexicographically.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p>
<dl> 
<dt>-p, --print-nodes</dt> 
<dd>Prints the before and after node status, in a format designed to allow the user to understand the node's most important parameters. See the man page <b>htools</b>(1) for more details about this option.</dd> 
<dt>-t <i>datafile</i>, --text-data=*datafile*</dt> 
<dd>The name of the file holding cluster information, to override the data in the JSON request itself. This is mostly used for debugging. The format of the file is described in the man page <b>htools</b>(1).</dd> 
<dt>--mond=*yes|no*</dt> 
<dd>If given the program will query all MonDs to fetch data from the supported data collectors over the network.</dd> 
<dt>--mond-data <i>datafile</i></dt> 
<dd>The name of the file holding the data provided by MonD, to override querying MonDs over the network. This is mostly used for debugging. The file must be in JSON format and present an array of JSON objects , one for every node, with two members. The first member named node is the name of the node and the second member named reports is an array of report objects. The report objects must be in the same format as produced by the monitoring agent.</dd> 
<dt>--ignore-dynu</dt> 
<dd>If given, all dynamic utilisation information will be ignored by assuming it to be 0. This option will take precedence over any data passed by the MonDs with the --mond and the --mond-data option.</dd> 
<dt>--ignore-soft-errors</dt> 
<dd>If given, all checks for soft errors will be omitted when searching for possible allocations. In this way a useful decision can be made even in overloaded clusters.</dd> 
<dt>--no-capacity-checks</dt> 
<dd>Normally, hail will only consider those allocations where all instances of a node can immediately restarted should that node fail. With this option given, hail will check only N+1 redundancy for DRBD instances.</dd> 
<dt>--restrict-allocation-to</dt> 
<dd>Only consider alloctions on the specified nodes. This overrides any restrictions given in the allocation request.</dd> 
<dt>--simulate <i>description</i></dt> 
<dd>Backend specification: similar to the <b>-t</b> option, this allows overriding the cluster data with a simulated cluster. For details about the description, see the man page <b>htools</b>(1).</dd> 
<dt>-S <i>filename</i>, --save-cluster=*filename*</dt> 
<dd>If given, the state of the cluster before and the iallocator run is saved to a file named <i>filename.pre-ialloc</i>, respectively <i>filename.post-ialloc</i>. This allows re-feeding the cluster state to any of the htools utilities via the -t option.</dd> 
<dt>-v</dt> 
<dd>This option increases verbosity and can be used for debugging in order to understand how the IAllocator request is parsed; it can be passed multiple times for successively more information.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>For the tag-exclusion configuration (see the manpage of hbal for more details), the list of which instance tags to consider as exclusion tags will be read from the cluster tags, configured as follows:</p>
<ul> <li>get all cluster tags starting with <b>htools:iextags:</b></li> <li>use their suffix as the prefix for exclusion tags</li>
</ul>
<p>For example, given a cluster tag like <b>htools:iextags:service</b>, all instance tags of the form <b>service:X</b> will be considered as exclusion tags, meaning that (e.g.) two instances which both have a tag <b>service:foo</b> will not be placed on the same primary node.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p> <h2>EXIT STATUS</h2>
<p>The exist status of the command will be zero, unless for some reason the algorithm fatally failed (e.g. wrong node or instance data).</p> <h2>BUGS</h2>
<p>Networks (as configured by <b>gnt-network</b>(8)) are not taken into account in Ganeti 2.7. The only way to guarantee that they work correctly is having your networks connected to all nodegroups. This will be fixed in a future version.</p> <h2>REPORTING BUGS</h2>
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
