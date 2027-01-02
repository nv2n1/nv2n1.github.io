---
title: "mon-collector(7)"
name: "mon-collector"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mon-collector/"
description: "mon-collector – Command line interface for the data collectors of the monitoring system"
---

<p>mon-collector – Command line interface for the data collectors of the monitoring system</p> <h2>SYNOPSIS</h2>
<pre><code>mon-collector {collector}</code></pre><h2>DESCRIPTION</h2>
<p>mon-collector is a suite of tools designed to provide a command line interface to the data collectors implemented by the ganeti monitoring system. mon-collector is also the generic binary that must be invoked specifying, as the first command line parameter, the name of the actual desired data collector to be run.</p>
<p>When executed, mon-collector will run the specified collector and will print its output to stdout, in JSON format.</p> <h2>COLLECTORS</h2> <h3>DISKSTATS</h3>
<p>diskstats [ [ <b>-f</b> | <b>--file</b> ] = <i>input-file</i> ]</p>
<p>Collects the information about the status of the disks of the system, as listed by /proc/diskstats, or by an alternate file with the same syntax specified on the command line.</p>
<p>The options that can be passed to the DRBD collector are as follows:</p>
<dl> 
<dt>-f <i>input-file</i>, --file=*input-file*</dt> 
<dd>Where to read the data from. Default if not specified: /proc/diskstats</dd>
</dl> <h3>DRBD</h3>
<p>drbd [ [ <b>-s</b> | <b>--drbd-status</b> ] = <i>status-file</i> ] [ [ <b>-p</b> | <b>--drbd-pairing</b>] = <i>pairing-file</i> ]</p>
<p>Collects the information about the version and status of the DRBD kernel module, and of the disks it is managing.</p>
<p>If <i>status-file</i> and <i>pairing-file</i> are specified, the status and the instance-minor paring information will be read from those files. Otherwise, the collector will read them, respectively, from /proc/drbd and from the Confd server.</p>
<p>The options that can be passed to the DRBD collector are as follows:</p>
<dl> 
<dt>-s <i>status-file</i>, --drbd-status=*status-file*</dt> 
<dd>Read the DRBD status from the specified file instead of /proc/drbd.</dd> 
<dt>-p <i>pairing-file</i>, --drbd-pairing=*pairing-file*</dt> 
<dd>Read the information about the pairing between instances and DRBD minors from the specified file instead of asking the Confd servers for them.</dd>
</dl> <h3>INSTANCE STATUS</h3>
<p>inst-status-xen [ [ <b>-a</b> | <b>--address</b> ] = <i>ip-address</i> ] [ [ <b>-p</b> | <b>--port</b> ] = <i>port-number</i> ]</p>
<p>Collects the information about the status of the instances of the current node. In order to perform this task, it needs to connect to the ConfD daemon to fetch some configuration information. The following parameters allow the user to specify the position where the daemon is listening, in case it's not the default one:</p>
<dl> 
<dt>-a <i>ip-address</i>, --address=*ip-address*</dt> 
<dd>The IP address the ConfD daemon is listening on.</dd> 
<dt>-p <i>port-number</i>, --port=*port-number*</dt> 
<dd>The port the ConfD daemon is listening on.</dd>
</dl> <h3>LOGICAL VOLUMES</h3>
<p>lv [ [ <b>-a</b> | <b>--address</b> ] = <i>ip-address</i> ] [ [ <b>-p</b> | <b>--port</b> ] = <i>port-number</i> ] [ [ <b>-f</b> | <b>--file</b> ] = <i>input-file</i> ] [ [ <b>-i</b> | <b>--instances</b> ] = <i>instances-file</i> ]</p>
<p>Collects the information about the logical volumes of the current node.</p>
<p>In order to perform this task, it needs to interact with the lvs command line tool and to connect to the ConfD daemon to fetch some configuration information. The following parameters allow the user to specify the position where the daemon is listening, in case it's not the default one:</p>
<dl> 
<dt>-a <i>ip-address</i>, --address=*ip-address*</dt> 
<dd>The IP address the ConfD daemon is listening on.</dd> 
<dt>-p <i>port-number</i>, --port=*port-number*</dt> 
<dd>The port the ConfD daemon is listening on.</dd>
</dl>
<p>Instead of accessing the live data on the cluster, the tool can also read data serialized on files (mainly for testing purposes). Namely:</p>
<dl> 
<dt>-f <i>input-file</i>, --file <i>input-file</i></dt> 
<dd>The name of the file containing a recorded output of the lvs tool.</dd> 
<dt>-i <i>instances-file</i>, --instances=*instances-file*</dt> 
<dd>The name of the file containing a JSON serialization of instances the current node is primary and secondary for, listed as:</dd>
<dd> <pre>([Instance], [Instance])
    </pre> </dd></dl>
<p>where the first list contains the instances the node is primary for, the second list those the node is secondary for.</p> <h2>REPORTING BUGS</h2>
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
