---
title: "harep(1)"
name: "harep"
section: "1"
letter: "h"
url: "/docs/linux/man/1-harep/"
description: "harep – Ganeti auto-repair tool"
---

<p>harep – Ganeti auto-repair tool</p> <h2>SYNOPSIS</h2>
<p>harep [ [-L | --luxi ] = socket ] [ --job-delay = seconds ] [ --dry-run ]</p><p>harep --version</p><h2>DESCRIPTION</h2>
<p>Harep is the Ganeti auto-repair tool. It is able to detect that an instance is broken and to generate a sequence of jobs that will fix it, in accordance to the policies set by the administrator. At the moment, only repairs for instances using the disk templates plain or drbd are supported.</p>
<p>Harep is able to recognize what state an instance is in (healthy, suspended, needs repair, repair disallowed, pending repair, repair failed) and to lead it through a sequence of steps that will bring the instance back to the healthy state. Therefore, harep is mainly meant to be run regularly and frequently using a cron job, so that it can actually follow the instance along all the process. At every run, harep will update the tags it adds to instances that describe its repair status, and will submit jobs that actually perform the required repair operations.</p>
<p>By default, harep only reports on the health status of instances, but doesn't perform any action, as they might be potentially dangerous. Therefore, harep will only touch instances that it has been explicitly authorized to work on.</p>
<p>The tags enabling harep, can be associated to single instances, or to a nodegroup or to the whole cluster, therefore affecting all the instances they contain. The possible tags share the common structure:</p>
<dl> 
 
<dd> <pre>ganeti:watcher:autorepair:&lt;type&gt;
    </pre> </dd>
</dl>
<p>where &lt;type&gt; can have the following values:</p>
<ul> <li>fix-storage: allow disk replacement or fix the backend without affecting the instance itself (broken DRBD secondary)</li> <li>migrate: allow instance migration. Note, however, that current harep does not submit migrate jobs; so, currently, this permission level is equivalent to fix-storage.</li> <li>failover: allow instance reboot on the secondary; this action is taken, if the primary node is offline.</li> <li>reinstall: allow disks to be recreated and the instance to be reinstalled</li>
</ul>
<p>Each element in the list of tags, includes all the authorizations of the previous one, with fix-storage being the least powerful and reinstall being the most powerful.</p>
<p>In case multiple autorepair tags act on the same instance, only one can actually be active. The conflict is solved according to the following rules:</p>
<dl> 
<dt>1.</dt> 
<dd>if multiple tags are in the same object, the least destructive takes precedence.</dd> 
<dt>2.</dt> 
<dd>if the tags are across objects, the nearest tag wins.</dd>
</dl>
<p>Example: A cluster has instances I1 and I2, where I1 has the failover tag, and the cluster has both fix-storage and reinstall. The I1 instance will be allowed to failover, the I2 instance only to fix-storage.</p> <h2>LIMITATIONS</h2>
<p>Harep doesn't do any hardware failure detection on its own, it relies on nodes being marked as offline by the administrator.</p>
<p>Also harep currently works only for instances with the drbd and plain disk templates.</p>
<p>Using the data model of <b>htools</b>(1), harep cannot distinguish between drained and offline nodes. In particular, it will (permission provided) failover instances also in situations where a migration would have been enough. In particular, handling of node draining is better done using <b>hbal</b>(1), which will always submit migration jobs, however is the permission to fall back to failover.</p>
<p>These issues will be addressed by a new maintenance daemon in future Ganeti versions, which will supersede harep.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p>
<dl> 
<dt>-L <i>socket</i>, --luxi=*socket*</dt> 
<dd>collect data via Luxi, optionally using the given <i>socket</i> path.</dd> 
<dt>--job-delay=*seconds*</dt> 
<dd>insert this much delay before the execution of repair jobs to allow the tool to continue processing instances.</dd> 
<dt>--dry-run</dt> 
<dd>only show which operations would be carried out, but do nothing, even on instances where tags grant the appropriate permissions. Note that harep keeps the state of repair operations in instance tags; therefore, only the operations of the next round of actions can be inspected.</dd>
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
