---
title: "ganeti-noded(8)"
name: "ganeti-noded"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganeti-noded/"
description: "ganeti-noded – Ganeti node daemon"
---

<p>ganeti-noded - Ganeti node daemon</p> <h2>Synopsis</h2>
<p>ganeti-noded [-f] [-d] [-p PORT] [-b ADDRESS] [-i INTERFACE]</p><p>[--max-clients CLIENTS] [--no-mlock] [--syslog] [--no-ssl]</p><p>[-K SSL_KEY_FILE] [-C SSL_CERT_FILE]</p><h2>DESCRIPTION</h2>
<p>The <b>ganeti-noded</b> is the daemon which is responsible for the node functions in the Ganeti system.</p>
<p>By default, in order to be able to support features such as node powercycling even on systems with a very damaged root disk, <b>ganeti-noded</b> locks itself in RAM using <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2). You can disable this feature by passing in the --no-mlock to the daemon.</p>
<p>For testing purposes, you can give the -f option and the program won't detach from the running terminal.</p>
<p>Debug-level message can be activated by giving the -d option.</p>
<p>Logging to syslog, rather than its own log file, can be enabled by passing in the --syslog option.</p>
<p>The <b>ganeti-noded</b> daemon listens to port 1811 TCP, on all interfaces, by default. The port can be overridden by an entry in the services database (usually /etc/services) or by passing the -p option. The -b option can be used to specify the address to bind to (defaults to 0.0.0.0); alternatively, the -i option can be used to specify the interface to bind do.</p>
<p>The maximum number of simultaneous client connections may be configured with the --max-clients option. This defaults to 20. Connections above this count are accepted, but no responses are sent until enough connections are closed.</p>
<p>Ganeti noded communication is protected via SSL, with a key generated at cluster init time. This can be disabled with the --no-ssl option, or a different SSL key and certificate can be specified using the -K and -C options.</p> <h3>ROLE</h3>
<p>The role of the node daemon is to do almost all the actions that change the state of the node. Things like creating disks for instances, activating disks, starting/stopping instance and so on are done via the node daemon.</p>
<p>Also, in some cases the startup/shutdown of the master daemon are done via the node daemon, and the cluster IP address is also added/removed to the master node via it.</p>
<p>If the node daemon is stopped, the instances are not affected, but the master won't be able to talk to that node.</p> <h3>COMMUNICATION PROTOCOL</h3>
<p>Currently the master-node RPC is done using a simple RPC protocol built using JSON over HTTP(S).</p> <h2>REPORTING BUGS</h2>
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
