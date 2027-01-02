---
title: "gnt-filter(8)"
name: "gnt-filter"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-filter/"
description: "gnt-filter – Ganeti job filter rule administration"
---

<p>gnt-filter - Ganeti job filter rule administration</p> <h2>Synopsis</h2>
<pre><code>gnt-filter {command} [options...] [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-filter</b> command is used for managing job filter rules in the Ganeti system. Filter rules are used by the Ganeti job scheduler to determine which jobs should be accepted, rejected, paused or rate-limited.</p>
<p>Filter rules consist of the following:</p>
<ul> <li>A UUID, used to refer to existing filters.</li> <li>A watermark. This is the highest job id ever used, as valid in the moment when the filter was added or replaced.</li> <li>A priority. This is a non-negative integer. Filters are processed in order of increasing priority. While there is a well-defined order in which rules of the same priority are evaluated (increasing watermark, then the UUID, are taken as tie breakers), it is not recommended to have rules of the same priority that overlap and have different actions associated.</li> <li>A list of predicates to be matched against the job.</li>
</ul> <p>A predicate is a list, with the first element being the name of the predicate and the rest being parameters suitable for that predicate. Most predicates take a single parameter, which is a boolean expression formulated in the of the Ganeti query language. The currently supported predicate names are:</p>
<ul> <li>jobid. Only parameter is a boolean expression. For this expression, there is only one field available, id, which represents the id the job to be filtered. In all value positions, the string watermark is replaced by the value of the watermark of the filter rule.</li> <li>opcode. Only parameter is a boolean expression. For this expression, OP_ID and all other fields present in the opcode are available. This predicate will hold true, if the expression is true for at least one opcode in the job.</li> <li>reason. Only parameter is a boolean expression. For this expression, the three fields source, reason, timestamp of reason trail entries are available. This predicate is true, if one of the entries of one of the opcodes in this job satisfies the expression.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>An action. One of:</dd>
</dl> <ul> <li>ACCEPT. The job will be accepted; no further filter rules are applied.</li> <li>PAUSE. The job will be accepted to the queue and remain there; however, it is not executed. Has no effect if the job is already running.</li> <li>REJECT. The job is rejected. If it is already in the queue, it will be cancelled.</li> <li>CONTINUE. The filtering continues processing with the next rule. Such a rule will never have any direct or indirect effect, but it can serve as documentation for a &quot;normally present, but currently disabled&quot; rule.</li> <li>RATE_LIMIT n, where n is a positive integer. The job will be held in the queue while n or more jobs where this rule applies are running. Jobs already running when this rule is added are not changed. Logically, this rule is applied job by job sequentially, so that the number of jobs where this rule applies is limited to n once the jobs running at rule addition have finished.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>A reason trail, in the same format as reason trails for job opcodes (see the --reason option in <b>ganeti</b>(7)). This allows to find out which maintenance (or other reason) caused the addition of this filter rule.</dd>
</dl> <h2>COMMANDS</h2> <h3>ADD</h3>
<p><b>add</b></p>
<p>[--priority=*priority*]</p>
<p>[--predicates=*predicates*]</p>
<p>[--action=*action*]</p>
<p>Creates a new filter rule. A UUID is automatically assigned.</p>
<p>The --priority option sets the priority of the filter. It is a non-negative integer. Default: 0 (the highest possible priority).</p>
<p>The --predicates option sets the predicates of the filter. It is a list of predicates in the format described in the <b>DESCRIPTION</b> above. Default: [] (no predicate, filter always matches).</p>
<p>The --action option sets the action of the filter. It is one of the strings ACCEPT, PAUSE, REJECT, CONTINUE, or RATE_LIMIT n (see the <b>DESCRIPTION</b> above). Default: CONTINUE.</p>
<p>See <b>ganeti</b>(7) for a description of --reason and other common options.</p> <h3>REPLACE</h3>
<p><b>replace</b></p>
<p>[--priority=*priority*]</p>
<p>[--predicates=*predicates*]</p>
<p>[--action=*action*]</p>
<p>[--reason=*reason*]</p>
<p>{<i>filter-uuid</i>}</p>
<p>Replaces a filter rule, or creates one if it doesn't already exist.</p>
<p>Accepts all options described above in ADD.</p>
<p>When being replaced, the filter will be assigned an updated watermark.</p>
<p>See <b>ganeti</b>(7) for a description of --reason and other common options.</p> <h3>DELETE</h3>
<p><b>delete</b> {<i>filter-uuid</i>}</p>
<p>Deletes the indicated filter rule.</p> <h3>LIST</h3>
<p><b>list</b> [--no-headers] [--separator=*separator*] [-v]</p>
<p>[-o <i>[+]field,...</i>] [filter-uuid...]</p>
<p>Lists all existing filters in the cluster. If no filter UUIDs are given, then all filters are included. Otherwise, only the given filters will be listed.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o option takes a comma-separated list of output fields. If the value of the option starts with the character +, the new fields will be added to the default list. This allows to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>The available fields and their meaning are:</p>
<dl> 
<dt>action</dt> 
<dd>Action</dd> 
<dt>predicates</dt> 
<dd>Predicates</dd> 
<dt>priority</dt> 
<dd>Priority</dd> 
<dt>reason_trail</dt> 
<dd>Reason trail</dd> 
<dt>uuid</dt> 
<dd>Network UUID</dd> 
<dt>watermark</dt> 
<dd>Watermark</dd>
</dl> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>List available fields for filters.</p> <h3>INFO</h3>
<p><b>info</b> [filter-uuid...]</p>
<p>Displays information about a given filter.</p> <h2>EXAMPLES</h2>
<p>Draining the queue. :</p>
<dl> 
 
<dd> <pre>gnt-filter add '--predicates=[[&quot;jobid&quot;, [&quot;&gt;&quot;, &quot;id&quot;, &quot;watermark&quot;]]]' --action=REJECT
    </pre> </dd>
</dl>
<p>Soft draining could be achieved by replacing REJECT by PAUSE in the above example.</p>
<p>Pausing all new jobs not belonging to a specific maintenance. :</p>
<dl> 
 
<dd> <pre>gnt-filter add --priority=0 '--predicates=[[&quot;reason&quot;, [&quot;=~&quot;, &quot;reason&quot;, &quot;maintenance pink bunny&quot;]]]' --action=ACCEPT
gnt-filter add --priority=1 '--predicates=[[&quot;jobid&quot;, [&quot;&gt;&quot;, &quot;id&quot;, &quot;watermark&quot;]]]' --action=PAUSE
    </pre> </dd>
</dl>
<p>Cancelling all queued instance creations and disallowing new such jobs. :</p>
<dl> 
 
<dd> <pre>gnt-filter add '--predicates=[[&quot;opcode&quot;, [&quot;=&quot;, &quot;OP_ID&quot;, &quot;OP_INSTANCE_CREATE&quot;]]]' --action=REJECT
    </pre> </dd>
</dl>
<p>Limiting the number of simultaneous instance disk replacements to 10 in order to throttle replication traffic. :</p>
<dl> 
 
<dd> <pre>gnt-filter add '--predicates=[[&quot;opcode&quot;, [&quot;=&quot;, &quot;OP_ID&quot;, &quot;OP_INSTANCE_REPLACE_DISKS&quot;]]]' '--action=RATE_LIMIT 10'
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
