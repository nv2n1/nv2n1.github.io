---
title: "ganeti-wconfd(8)"
name: "ganeti-wconfd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganeti-wconfd/"
description: "ganeti-wconfd – Ganeti configuration writing daemon"
---

<p>ganeti-wconfd - Ganeti configuration writing daemon</p> <h2>Synopsis</h2>
<pre><code>ganeti-wcond [-f] [-d] [--syslog] [--no-user-checks] [--no-voting --yes-do-it] [--force-node]</code></pre><h2>DESCRIPTION</h2>
<p><b>ganeti-wconfd</b> is the daemon that has authoritative knowledge about the configuration and is the only entity that can accept changes to it. All jobs that need to modify the configuration will do so by sending appropriate requests to this daemon.</p>
<p>For testing purposes, you can give the -f option and the program won't detach from the running terminal.</p>
<p>Debug-level message can be activated by giving the -d option.</p>
<p>Logging to syslog, rather than its own log file, can be enabled by passing in the --syslog option.</p>
<p>The <b>ganeti-wconfd</b> daemon listens on a Unix socket (/var/run/ganeti/socket/ganeti-query) on which it accepts all requests in an internal protocol format, used by Ganeti jobs.</p>
<p>The daemon will refuse to start if the user and group do not match the one defined at build time; this behaviour can be overridden by the --no-user-checks option.</p>
<p>The daemon will refuse to start if it cannot verify that the majority of cluster nodes believes that it is running on the master node. To allow failover in a two-node cluster, this can be overridden by the --no-voting option. As it this is dangerous, the --yes-do-it option has to be given as well. Also, if the option --force-node is given, it will accept to run on a non-master node; it should not be necessary to give this option manually, but gnt-cluster masterfailover will use it internally to start the daemon in order to update the master-node information in the configuration.</p> <h2>REPORTING BUGS</h2>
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
