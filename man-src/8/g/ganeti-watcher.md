---
title: "ganeti-watcher(8)"
name: "ganeti-watcher"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganeti-watcher/"
description: "ganeti-watcher – Ganeti cluster watcher"
---

<p>ganeti-watcher - Ganeti cluster watcher</p> <h2>Synopsis</h2>
<pre><code>ganeti-watcher [--debug] [--job-age=*age* ] [--ignore-pause] [--rapi-ip=*IP*] [--no-verify-disks] [--no-strict]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ganeti-watcher</b> is a periodically run script which is responsible for keeping the instances in the correct status. It has two separate functions, one for the master node and another one that runs on every node.</p>
<p>If the watcher is disabled at cluster level (via the <b>gnt-cluster</b> <b>watcher pause</b> command), it will exit without doing anything. The cluster-level pause can be overridden via the --ignore-pause option, for example if during a maintenance the watcher needs to be disabled in general, but the administrator wants to run it just once.</p>
<p>The --debug option will increase the verbosity of the watcher and also activate logging to the standard error.</p>
<p>The --no-strict option runs the group verify disks job in a non-strict mode. This only verifies those disks whose node locks could be acquired in a best-effort attempt and will skip nodes that are recognized as busy with other jobs.</p>
<p>The --rapi-ip option needs to be set if the RAPI daemon was started with a particular IP (using the -b option). The two options need to be exactly the same to ensure that the watcher can reach the RAPI interface.</p> <h3>Master operations</h3>
<p>Its primary function is to try to keep running all instances which are marked as <i>up</i> in the configuration file, by trying to start them a limited number of times.</p>
<p>Another function is to &quot;repair&quot; DRBD links by reactivating the block devices of instances which have secondaries on nodes that have been rebooted.</p>
<p>Additionally, it will verify and repair degraded DRBD disks; this will not happen, if the --no-verify-disks option is given.</p>
<p>The watcher will also archive old jobs (older than the age given via the --job-age option, which defaults to 6 hours), in order to keep the job queue manageable.</p> <h3>Node operations</h3>
<p>The watcher will restart any down daemons that are appropriate for the current node.</p>
<p>In addition, it will execute any scripts which exist under the &quot;watcher&quot; directory in the Ganeti hooks directory (/etc/ganeti/hooks). This should be used for lightweight actions, like starting any extra daemons.</p>
<p>If the cluster parameter maintain_node_health is enabled, then the watcher will also shutdown instances and DRBD devices if the node is declared as offline by known master candidates.</p>
<p>The watcher does synchronous queries but will submit jobs for executing the changes. Due to locking, it could be that the jobs execute much later than the watcher submits them.</p> <h2>FILES</h2>
<p>The command has a set of state files (one per group) located at /var/lib/ganeti/watcher.GROUP-UUID.data (only used on the master) and a log file at /var/log/ganeti/watcher.log. Removal of either file(s) will not affect correct operation; the removal of the state file will just cause the restart counters for the instances to reset to zero, and mark nodes as freshly rebooted (so for example DRBD minors will be re-activated).</p>
<p>In some cases, it's even desirable to reset the watcher state, for example after maintenance actions, or when you want to simulate the reboot of all nodes, so in this case, you can remove all state files:</p>
<dl> 
 
<dd> <pre>rm -f /var/lib/ganeti/watcher.*.data
rm -f /var/lib/ganeti/watcher.*.instance-status
rm -f /var/lib/ganeti/instance-status
    </pre> </dd>
</dl>
<p>And then re-run the watcher.</p> <h2>REPORTING BUGS</h2>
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
