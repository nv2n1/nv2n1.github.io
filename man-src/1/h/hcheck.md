---
title: "hcheck(1)"
name: "hcheck"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcheck/"
description: "hcheck – Cluster checker"
---

<p>hcheck – Cluster checker</p> <h2>SYNOPSIS</h2>
<p>hcheck {backend options...} [algorithm options...] [reporting options...]</p><p>hcheck --version</p><p>Backend options:</p><p>{ -m cluster | -L[ path ] |-t** data-file | -I path }</p><p>Algorithm options:</p><p>[ --no-simulation ] [ --max-cpu *cpu-ratio* ] [ --min-disk *disk-ratio* ] [ -l *limit* ] [ -e *score* ] [ -g *delta* ] [ --min-gain-limit *threshold* ] [ -O *name...* ] [ --no-disk-moves ] [ --no-instance-moves ] [ -U *util-file* ] [ --ignore-dynu ] [ --ignore-soft-errors ] [ --evac-mode ] [ --select-instances *inst...* ] [ --exclude-instances *inst...* ] [ --no-capacity-checks ]</p><p>Reporting options:</p><p>[--machine-readable[=*CHOICE*] ] [ -p[ *fields* ] ] [ --print-instances ] [ -v... | -q ]</p><h2>DESCRIPTION</h2>
<p>hcheck is the cluster checker. It prints information about cluster's health and checks whether a rebalance done using <b>hbal</b> would help.</p>
<p>This information can be presented in both human-readable and machine-readable way.</p>
<p>Note that it does not take any action, only performs a rebalance simulation if necessary.</p>
<p>For more information about the algorithm details check <b>hbal</b>(1).</p>
<p>Additionally, hcheck also checks if the cluster is globally N+1 redundant. That is, it checks for every node, if after failing over the DRBD instances all instances on that node that with disks externally stored can be restarted on some other node.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--no-simulation</dt> 
<dd>Only perform checks based on current cluster state, without trying to simulate rebalancing.</dd> 
<dt>--no-capacity-checks</dt> 
<dd>Do not check for global N+1 redundancy, i.e., do not warn if the shared-storage instances of one node cannot be moved to the others should that node fail.</dd>
</dl>
<p>For a detailed description about the options listed above have a look at <b>htools</b>(1), <b>hspace</b>(1) and <b>hbal</b>(1).</p> <h2>REPORTING BUGS</h2>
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
