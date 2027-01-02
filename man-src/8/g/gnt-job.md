---
title: "gnt-job(8)"
name: "gnt-job"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-job/"
description: "gnt-job – Job commands"
---

<p>gnt-job - Job commands</p> <h2>Synopsis</h2>
<pre><code>gnt-job {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-job</b> is used for examining and manipulating the job queue.</p> <h2>COMMANDS</h2> <h3>ARCHIVE</h3>
<p><b>archive</b> {job-id...}</p>
<p>This command can be used to archive job by their IDs. Only jobs that have finished execution (i.e either <i>success</i>, <i>error</i> or <i>canceled</i> jobs).</p> <h3>AUTOARCHIVE</h3>
<p><b>autoarchive</b> {<i>age</i> | all}</p>
<p>Archive jobs by their age. This command can archive jobs older than <i>age</i> seconds, or alternatively all finished jobs can be archived if the string all is passed.</p> <h3>CANCEL</h3>
<p><b>cancel</b></p>
<p>{[--force] [--kill] {--pending | --queued | --waiting} |</p>
<p> *job-id* ...}</p>
<p>Cancel the job(s) identified by the given <i>job id</i>. Only jobs that have not yet started to run can be canceled; that is, jobs in either the <i>queued</i> or <i>waiting</i> state. To skip a confirmation, pass --force. --queued and waiting can be used to cancel all jobs in the respective state, --pending includes both.</p>
<p>If the --kill option is given, jobs will be killed, even if in <i>running</i> state, using SIGKILL in the latter case. This is dangerous, as the job will not have the chance to do any clean up; so it will most likely leave any objects it touched in an inconsistent state.</p> <h3>CHANGE-PRIORITY</h3>
<p><b>change-priority</b> --priority {low | normal | high}</p>
<p>{[--force] {--pending | --queued | --waiting} | <i>job-id</i>...}</p>
<p>Changes the priority of one or multiple pending jobs. Jobs currently running have only the priority of remaining opcodes changed. --priority must be specified. --queued and waiting can be used to re-prioritize all jobs in the respective state, --pending includes both. To skip a confirmation, pass --force.</p> <h3>INFO</h3>
<p><b>info</b> {<i>job-id</i>...}</p>
<p>Show detailed information about the given job id(s). If no job id is given, all jobs are examined (warning, this is a lot of information).</p> <h3>LIST</h3>
<p><b>list</b> [--no-headers] [--separator=*SEPARATOR*]</p>
<p>[-o <i>[+]FIELD,...</i>] [--filter] [job-id...]</p>
<p>Lists the jobs and their status. By default, the job id, job status, and a small job description is listed, but additional parameters can be selected.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -o option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>archived</dt> 
<dd>Whether job is archived</dd> 
<dt>end_ts</dt> 
<dd>Timestamp of job end (tuple containing seconds and microseconds)</dd> 
<dt>id</dt> 
<dd>Job ID</dd> 
<dt>opend</dt> 
<dd>List of opcode execution end timestamps</dd> 
<dt>opexec</dt> 
<dd>List of opcode execution start timestamps (after acquiring locks)</dd> 
<dt>oplog</dt> 
<dd>List of opcode output logs</dd> 
<dt>oppriority</dt> 
<dd>List of opcode priorities</dd> 
<dt>opresult</dt> 
<dd>List of opcodes results</dd> 
<dt>ops</dt> 
<dd>List of all opcodes</dd> 
<dt>opstart</dt> 
<dd>List of opcode start timestamps (before acquiring locks)</dd> 
<dt>opstatus</dt> 
<dd>List of opcodes status</dd> 
<dt>priority</dt> 
<dd>Current job priority (19 to -20)</dd> 
<dt>received_ts</dt> 
<dd>Timestamp of when job was received (tuple containing seconds and microseconds)</dd> 
<dt>start_ts</dt> 
<dd>Timestamp of job start (tuple containing seconds and microseconds)</dd> 
<dt>status</dt> 
<dd>Job status</dd> 
<dt>summary</dt> 
<dd>List of per-opcode summaries</dd>
</dl>
<p>If the value of the option starts with the character +, the new fields will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>To include archived jobs in the list the --archived option can be used.</p>
<p>The following options can be used to show only specific jobs:</p>
<dl> 
<dt>--pending</dt> 
<dd>Show only jobs pending execution.</dd> 
<dt>--running</dt> 
<dd>Show jobs currently running only.</dd> 
<dt>--error</dt> 
<dd>Show failed jobs only.</dd> 
<dt>--finished</dt> 
<dd>Show finished jobs only.</dd>
</dl>
<p>If exactly one argument is given and it appears to be a query filter (see <b>ganeti</b>(7)), the query result is filtered accordingly. For ambiguous cases (e.g. a single field name as a filter) the --filter (-F) option forces the argument to be treated as a filter.</p> <h3>LIST-FIELDS</h3>
<p><b>list-fields</b> [field...]</p>
<p>Lists available fields for jobs.</p> <h3>WAIT</h3>
<p><b>wait</b> {<i>job-id</i>}</p>
<p>Wait for the job by the given <i>job-id</i> to finish; do not produce any output.</p> <h3>WATCH</h3>
<p><b>watch</b> {<i>job-id</i>}</p>
<p>This command follows the output of the job by the given <i>job-id</i> and prints it.</p> <h2>REPORTING BUGS</h2>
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
