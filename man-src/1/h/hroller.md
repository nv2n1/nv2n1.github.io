---
title: "hroller(1)"
name: "hroller"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hroller/"
description: "hroller – Cluster rolling maintenance scheduler for Ganeti"
---

<p>hroller – Cluster rolling maintenance scheduler for Ganeti</p> <h2>SYNOPSIS</h2>
<p>hroller {backend options...} [algorithm options...] [reporting options...]</p><p>hroller --version</p><p>Backend options:</p><p>{ -m cluster | -L[ path ] | -t data-file | -I path }</p><p>[ --force ]</p><p>Algorithm options:</p><p>[ -G *name* ] [ -O *name...* ] [ --node-tags tag,.. ] [ --skip-non-redundant ]</p><p>[ --offline-maintenance ] [ --ignore-non-redundant ]</p><p>Reporting options:</p><p>[ -v... | -q ] [ -S *file* ] [ --one-step-only ] [ --print-moves ]</p><h2>DESCRIPTION</h2>
<p>hroller is a cluster maintenance reboot scheduler. It can calculate which set of nodes can be rebooted at the same time while avoiding having both primary and secondary nodes being rebooted at the same time.</p>
<p>For backends that support identifying the master node (currently RAPI and LUXI), the master node is scheduled as the last node in the last reboot group. Apart from this restriction, larger reboot groups are put first.</p> <h3>ALGORITHM FOR CALCULATING OFFLINE REBOOT GROUPS</h3>
<p>hroller will view the nodes as vertices of an undirected graph, with two kind of edges. Firstly, there are edges from the primary to the secondary node of every instance. Secondly, two nodes are connected by an edge if they are the primary nodes of two instances that have the same secondary node. It will then color the graph using a few different heuristics, and return the minimum-size color set found. Node with the same color can then simultaneously migrate all instance off to their respective secondary nodes, and it is safe to reboot them simultaneously.</p> <h2>OPTIONS</h2>
<p>For a description of the standard options check <b>htools</b>(1) and <b>hbal</b>(1).</p>
<dl> 
<dt>--force</dt> 
<dd>Do not fail, even if the master node cannot be determined.</dd> 
<dt>--node-tags <i>tag,...</i></dt> 
<dd>Restrict to nodes having at least one of the given tags.</dd> 
<dt>--full-evacuation</dt> 
<dd>Also plan moving secondaries out of the nodes to be rebooted. For each instance the move is at most a migrate (if it was primary on that node) followed by a replace secondary.</dd> 
<dt>--skip-non-redundant</dt> 
<dd>Restrict to nodes not hosting any non-redundant instance.</dd> 
<dt>--offline-maintenance</dt> 
<dd>Pretend that all instances are shutdown before the reboots are carried out. I.e., only edges from the primary to the secondary node of an instance are considered.</dd> 
<dt>--ignore-non-redundant</dt> 
<dd>Pretend that the non-redundant instances do not exist, and only take instances with primary and secondary node into account.</dd> 
<dt>--one-step-only</dt> 
<dd>Restrict to the first reboot group. Output the group one node per line.</dd> 
<dt>--print-moves</dt> 
<dd>After each group list for each affected instance a node where it can be evacuated to. The moves are computed under the assumption that after each reboot group, all instances are moved back to their initial position.</dd>
</dl> <h2>BUGS</h2>
<p>If instances are online the tool should refuse to do offline rolling maintenances, unless explicitly requested.</p>
<p>End-to-end shelltests should be provided.</p> <h2>EXAMPLES</h2> <h3>Online Rolling reboots, using tags</h3>
<p>Selecting by tags and getting output for one step only can be used for planing the next maintenance step. :</p>
<dl> 
 
<dd> <pre>$ hroller --node-tags needsreboot --one-step-only -L
'First Reboot Group'
 node1.example.com
 node3.example.com
    </pre> </dd>
</dl>
<p>Typically these nodes would be drained and migrated. :</p>
<dl> 
 
<dd> <pre>$ GROUP=`hroller --node-tags needsreboot --one-step-only --no-headers -L`
$ for node in $GROUP; do gnt-node modify -D yes $node; done
$ for node in $GROUP; do gnt-node migrate -f --submit $node; done
    </pre> </dd>
</dl>
<p>After maintenance, the tags would be removed and the nodes undrained.</p> <h3>Offline Rolling node reboot output</h3>
<p>If all instances are shut down, usually larger node groups can be found. :</p>
<dl> 
 
<dd> <pre>$ hroller --offline-maintenance -L
'Node Reboot Groups'
node1.example.com,node3.example.com,node5.example.com
node8.example.com,node6.example.com,node2.example.com
node7.example.com,node4.example.com
    </pre> </dd>
</dl> <h3>Rolling reboots with non-redundant instances</h3>
<p>By default, hroller plans capacity to move the non-redundant instances out of the nodes to be rebooted. If requested, appropriate locations for the non-redundant instances can be shown. The assumption is that instances are moved back to their original node after each reboot; these back moves are not part of the output. :</p>
<dl> 
 
<dd> <pre>$ hroller --print-moves -L
'Node Reboot Groups'
node-01-002,node-01-003
  inst-20 node-01-001
  inst-21 node-01-000
  inst-30 node-01-005
  inst-31 node-01-004
node-01-004,node-01-005
  inst-40 node-01-001
  inst-41 node-01-000
  inst-50 node-01-003
  inst-51 node-01-002
node-01-001,node-01-000
  inst-00 node-01-002
  inst-01 node-01-003
  inst-10 node-01-005
  inst-11 node-01-004
    </pre> </dd>
</dl> <h2>REPORTING BUGS</h2>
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
