---
title: "hscan(1)"
name: "hscan"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hscan/"
description: "hscan – Scan clusters via RAPI and save node/instance data"
---

<p>hscan – Scan clusters via RAPI and save node/instance data</p> <h2>SYNOPSIS</h2>
<p>hscan [-p] [--no-headers] [-d path ] cluster...</p><p>hscan --version</p><h2>DESCRIPTION</h2>
<p>hscan is a tool for scanning clusters via RAPI and saving their data in the input format used by <b>hbal</b>(1) and <b>hspace</b>(1). It will also show a one-line score for each cluster scanned or, if desired, the cluster state as show by the <b>-p</b> option to the other tools.</p>
<p>For each cluster, one file named <i>cluster</i><b>.data</b> will be generated holding the node and instance data. This file can then be used in <b>hbal</b>(1) or <b>hspace</b>(1) via the <i>-t</i> option. In case the cluster name contains slashes (as it can happen when the cluster is a fully-specified URL), these will be replaced with underscores.</p>
<p>The one-line output for each cluster will show the following:</p>
<dl> 
<dt>Name</dt> 
<dd>The name of the cluster (or the IP address that was given, etc.)</dd> 
<dt>Nodes</dt> 
<dd>The number of nodes in the cluster</dd> 
<dt>Inst</dt> 
<dd>The number of instances in the cluster</dd> 
<dt>BNode</dt> 
<dd>The number of nodes failing N+1</dd> 
<dt>BInst</dt> 
<dd>The number of instances living on N+1-failed nodes</dd> 
<dt>t_mem</dt> 
<dd>Total memory in the cluster</dd> 
<dt>f_mem</dt> 
<dd>Free memory in the cluster</dd> 
<dt>t_disk</dt> 
<dd>Total disk in the cluster</dd> 
<dt>f_disk</dt> 
<dd>Free disk space in the cluster</dd> 
<dt>Score</dt> 
<dd>The score of the cluster, as would be reported by <b>hbal</b>(1) if run on the generated data files.</dd>
</dl>
<p>In case of errors while collecting data, all fields after the name of the cluster are replaced with the error display.</p>
<p><b>Note:</b> this output format is not yet final so it should not be used for scripting yet.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p>
<dl> 
<dt>-p, --print-nodes</dt> 
<dd>Prints the node status for each cluster after the cluster's one-line status display, in a format designed to allow the user to understand the node's most important parameters. For details, see the man page for <b>htools</b>(1).</dd> 
<dt>-d <i>path</i></dt> 
<dd>Save the node and instance data for each cluster under <i>path</i>, instead of the current directory.</dd> 
<dt>-V, --version</dt> 
<dd>Just show the program version and exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exist status of the command will be zero, unless for some reason loading the input data failed fatally (e.g. wrong node or instance data).</p> <h2>BUGS</h2>
<p>The program does not check its input data for consistency, and aborts with cryptic errors messages in this case.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>$ hscan cluster1
Name     Nodes  Inst BNode BInst  t_mem  f_mem t_disk f_disk      Score
cluster1     2     2     0     0   1008    652    255    253 0.24404762
$ ls -l cluster1.data
-rw-r--r-- 1 root root 364 2009-03-23 07:26 cluster1.data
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
