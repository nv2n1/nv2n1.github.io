---
title: "ganeti-listrunner(8)"
name: "ganeti-listrunner"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganeti-listrunner/"
description: "ganeti-listrunner – Run commands in parallel over multiple machines"
---

<p>ganeti-listrunner – Run commands in parallel over multiple machines</p> <h2>SYNOPSIS</h2>
<pre><code>ganeti-listrunner -l logdir {-x executable | -c shell-cmd} {-f hostfile | -h hostlist} [-a aux-file] [-b batch-size] [-u username] [-A]</code></pre><h2>DESCRIPTION</h2>
<p><b>ganeti-listrunner</b> is a tool to run commands in parallel over multiple machines. It differs from dsh or other tools in that it asks for the password once (if not using ssh-agent) and then reuses the password to connect to all machines, thus being easily usable even when public key authentication or Kerberos authentication is not available.</p>
<p>It can run either a command or a script (which gets uploaded first and deleted after execution) on a list of hosts provided either via a file (one host per line) or as a comma-separated list on the commandline. The output (stdout and stderr are merged) of the remote execution is written to a logfile. One logfile per host is written.</p> <h2>OPTIONS</h2>
<p>The options that can be passed to the program are as follows:</p>
<dl> 
<dt>-l <i>logdir</i></dt> 
<dd>The directory under which the logfiles files should be written.</dd> 
<dt>-x <i>executable</i></dt> 
<dd>The executable to copy and run on the target hosts.</dd> 
<dt>-c <i>shell-cmd</i></dt> 
<dd>The shell command to run on the remote hosts.</dd> 
<dt>-f <i>hostfile</i></dt> 
<dd>The file with the target hosts, one hostname per line.</dd> 
<dt>-h <i>hostlist</i></dt> 
<dd>Comma-separated list of target hosts.</dd> 
<dt>-a <i>aux-file</i></dt> 
<dd>A file to copy to the target hosts. Can be given multiple times, in which case all files will be copied to the temporary directory. The executable or the shell command will be run from the (temporary) directory where these files have been copied.</dd> 
<dt>-b <i>batch-size</i></dt> 
<dd>The host list will be split into batches of batch-size which will be processed in parallel. The default if 15, and should be increased if faster processing is needed.</dd> 
<dt>-u <i>username</i></dt> 
<dd>Username to connect as instead of the default root username.</dd> 
<dt>-A</dt> 
<dd>Use an existing ssh-agent instead of password authentication.</dd> 
<dt>--args</dt> 
<dd>Arguments to pass to executable (-x).</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exist status of the command will be zero, unless it was aborted in some way (e.g. ^C).</p> <h2>EXAMPLE</h2>
<p>Run a command on a list of hosts:</p>
<dl> 
 
<dd> <pre>listrunner -l logdir -c &quot;uname -a&quot; -h host1,host2,host3
    </pre> </dd>
</dl>
<p>Upload a script, some auxiliary files and run the script:</p>
<dl> 
 
<dd> <pre>listrunner -l logdir -x runme.sh \
  -a seed.dat -a golden.dat \
  -h host1,host2,host3
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dsh</b>(1), <b><a href="/docs/linux/man/1-cssh/">cssh</a></b>(1)</p> <h2>REPORTING BUGS</h2>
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
