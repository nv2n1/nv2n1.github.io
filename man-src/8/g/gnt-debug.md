---
title: "gnt-debug(8)"
name: "gnt-debug"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnt-debug/"
description: "gnt-debug – Debug commands"
---

<p>gnt-debug - Debug commands</p> <h2>Synopsis</h2>
<pre><code>gnt-debug {command} [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gnt-debug</b> is used for debugging the Ganeti system.</p> <h2>COMMANDS</h2> <h3>IALLOCATOR</h3>
<p><b>iallocator</b> [--debug] [--dir <i>direction</i>] {--algorithm <i>allocator</i> } [--mode <i>mode</i>] [--mem <i>memory</i>] [--disks <i>diskS</i>] [--disk-template <i>template</i>] [--nics <i>nics</i>] [--os-type <i>OS</i>] [--vcpus <i>vcpus</i>] [--tags <i>tags</i>] {<i>instance-name</i>}</p>
<p>Executes a test run of the <i>iallocator</i> framework.</p>
<p>The command will build input for a given iallocator script (named with the --algorithm option), and either show this input data (if <i>direction</i> is in) or run the iallocator script and show its output (if <i>direction</i> is out).</p>
<p>If the <i>mode</i> is allocate, then an instance definition is built from the other arguments and sent to the script, otherwise (<i>mode</i> is relocate) an existing instance name must be passed as the first argument.</p>
<p>This build of Ganeti will look for iallocator scripts in the following directories: /usr/local/lib/ganeti/iallocators,/usr/lib/ganeti/iallocators; for more details about this framework, see the HTML or PDF documentation.</p> <h3>DELAY</h3>
<p><b>delay</b> [--debug] [--no-master] [--interruptible] [-n <i>node-name</i>...] {<i>duration</i>}</p>
<p>Run a test opcode (a sleep) on the master and on selected nodes (via an RPC call). This serves no other purpose but to execute a test operation.</p>
<p>The -n option can be given multiple times to select the nodes for the RPC call. By default, the delay will also be executed on the master, unless the --no-master option is passed.</p>
<p>The --interruptible option allows a running delay opcode to be interrupted by communicating with a special domain socket. If any data is sent to the socket, the delay opcode terminates. If this option is used, no RPCs are performed, but locks are still acquired.</p>
<p>The <i>delay</i> argument will be interpreted as a floating point number.</p> <h3>SUBMIT-JOB</h3>
<p><b>submit-job</b> [--verbose] [--timing-stats] [--job-repeat <i>n</i>] [--op-repeat <i>n</i>] [--each] {opcodes_file...}</p>
<p>This command builds a list of opcodes from files in JSON format and submits a job per file to the master daemon. It can be used to test options that are not available via command line.</p>
<p>The verbose option will additionally display the corresponding job IDs and the progress in waiting for the jobs; the timing-stats option will show some overall statistics including the number of total opcodes, jobs submitted and time spent in each stage (submit, exec, total).</p>
<p>The job-repeat and op-repeat options allow to submit multiple copies of the passed arguments; job-repeat will cause N copies of each job (input file) to be submitted (equivalent to passing the arguments N times) while op-repeat will cause N copies of each of the opcodes in the file to be executed (equivalent to each file containing N copies of the opcodes).</p>
<p>The each option allow to submit each job separately (using N SubmitJob LUXI requests instead of one SubmitManyJobs request).</p> <h3>TEST-JOBQUEUE</h3>
<p><b>test-jobqueue</b></p>
<p>Executes a few tests on the job queue. This command might generate failed jobs deliberately.</p> <h3>TEST_OSPARAMS</h3>
<p><b>test-osparams</b> {--os-parameters-secret <i>param</i>=*value*... }</p>
<p>Tests secret os parameter transmission.</p> <h3>LOCKS</h3>
<p><b>locks</b> [--no-headers] [--separator=*separator*] [-v]</p>
<p>[-o <i>[+]field,...</i>] [--interval=*seconds*]</p>
<p>Shows a list of locks in the master daemon.</p>
<p>The --no-headers option will skip the initial header line. The --separator option takes an argument which denotes what will be used between the output fields. Both these options are to help scripting.</p>
<p>The -v option activates verbose mode, which changes the display of special field states (see <b>ganeti</b>(7)).</p>
<p>The -o option takes a comma-separated list of output fields. The available fields and their meaning are:</p>
<dl> 
<dt>mode</dt> 
<dd>Mode in which the lock is currently acquired (exclusive or shared)</dd> 
<dt>name</dt> 
<dd>Lock name</dd> 
<dt>owner</dt> 
<dd>Current lock owner(s)</dd> 
<dt>pending</dt> 
<dd>Threads waiting for the lock</dd>
</dl>
<p>If the value of the option starts with the character +, the new fields will be added to the default list. This allows one to quickly see the default list plus a few other fields, instead of retyping the entire list of fields.</p>
<p>Use --interval to repeat the listing. A delay specified by the option value in seconds is inserted.</p> <h3>METAD</h3>
<p><b>metad</b> echo <i>text</i></p>
<p>Tests the WConf daemon by invoking its echo function.</p>
<p>A given text is sent to Metad through RPC, echoed back by Metad and printed to the console.</p> <h3>WCONFD</h3>
<p><b>wconfd</b> echo <i>text</i></p>
<p>Tests the WConf daemon by invoking its echo function.</p>
<p>A given text is sent to WConfd through RPC, echoed back by WConfd and printed to the console.</p>
<p><b>wconfd</b> cleanuplocks</p>
<p>A request to clean up all stale locks is sent to WConfd.</p>
<p><b>wconfd</b> listlocks <i>job-id</i></p>
<p>A request to list the locks owned by the given job id is sent to WConfd and the answer is displayed.</p>
<p><b>wconfd</b> listalllocks</p>
<p>A request to list all locks in use, directly or indirectly, is sent to WConfd and the answer is displayed.</p>
<p><b>wconfd</b> listalllocks</p>
<p>A request to list all locks in use, directly or indirectly, together with their respective direct owners is sent to WConfd and the answer is displayed.</p>
<p><b>wconfd</b> flushconfig</p>
<p>A request to ensure that the configuration is fully distributed to the master candidates.</p> <h2>REPORTING BUGS</h2>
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
