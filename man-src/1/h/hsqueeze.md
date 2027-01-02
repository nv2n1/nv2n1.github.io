---
title: "hsqueeze(1)"
name: "hsqueeze"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hsqueeze/"
description: "hsqueeze – Dynamic power management"
---

<p>hsqueeze – Dynamic power management</p> <h2>SYNOPSIS</h2>
<p>hsqueeze {backend options...} [algorithm options...] [reporting options...]</p><p>hsqueeze --version</p><p>Backend options:</p><p>{ -L[ path ] [-X]** | -t data-file }</p><p>Algorithm options:</p><p>[ --minimal-resources=*factor* ] [ --target-resources=*factor* ]</p><p>Reporting options:</p><p>[ -S *file* ] [ -C[*file*] ]</p><h2>DESCRIPTION</h2>
<p>hsqueeze does dynamic power management, by powering up or shutting down nodes, depending on the current load of the cluster. Currently, only suggesting nodes is implemented.</p> <h3>ALGORITHM</h3>
<p>hsqueeze considers all online non-master nodes with only externally mirrored instances as candidates for being taken offline. These nodes are iteratively, starting from the node with the least number of instances, added to the set of nodes to be put offline, if possible. A set of nodes is considered as suitable for being taken offline, if, after marking these nodes as offline, balancing the cluster by the algorithm used by <b>hbal</b>(1) yields a situation where all instances are located on online nodes, and each node has at least the target resources free for new instances.</p>
<p>All offline nodes with a tag starting with htools:standby are considered candidates for being taken online. Those nodes are taken online till balancing the cluster by the algorithm used by <b>hbal</b>(1) yields a situation where each node has at least the minimal resources free for new instances.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-L [<i>path</i>]</dt> 
<dd>Backend specification: collect data directly from the master daemon, which is to be contacted via LUXI (an internal Ganeti protocol). The option is described in the man page <b>htools</b>(1).</dd> 
<dt>-X</dt> 
<dd>When using the Luxi backend, hsqueeze can also execute the given commands.</dd>
</dl> <p>The execution of the job series can be interrupted, see below for signal handling.</p> <dl> 
<dt>-S <i>filename</i>, --save-cluster=*filename*</dt> 
<dd>If given, the state of the cluster before the squeezing is saved to the given file plus the extension &quot;original&quot; (i.e. <i>filename</i>.original), and the state at the end of the squeezing operation is saved to the given file plus the extension &quot;squeezed&quot; (i.e. <i>filename</i>.squeezed).</dd> 
<dt>-C[<i>filename</i>], --print-commands[=*filename*]</dt> 
<dd>If given, a shell script containing the commands to squeeze or unsqueeze the cluster are saved in a file with the given name; if no name is provided, they are printed to stdout.</dd> 
<dt>-t <i>datafile</i>, --text-data=*datafile*</dt> 
<dd>Backend specification: the name of the file holding node and instance information (if not collecting LUXI). This or one of the other backends must be selected. The option is described in the man page <b>htools</b>(1).</dd> 
<dt>--minimal-resources=*factor*</dt> 
<dd>Specify the amount of resources to be free on each node for hsqueeze not to consider onlining additional nodes. The value is reported a multiple of the standard instance specification, as taken from the instance policy.</dd> 
<dt>--target-resources=*factor*</dt> 
<dd>Specify the amount of resources to remain free on any node after squeezing. The value is reported a multiple of the standard instance specification, as taken from the instance policy.</dd>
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
