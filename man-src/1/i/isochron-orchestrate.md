---
title: "isochron-orchestrate(1)"
name: "isochron-orchestrate"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isochron-orchestrate/"
description: "isochron-orchestrate – Coordinate isochron daemons"
---

<p>isochron-orchestrate – Coordinate isochron daemons</p> <h2>SYNOPSIS</h2>
<pre><code>isochron orchestrate [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This command opens an orchestration file containing descriptions of daemons: how to reach them, their names, roles and parameters for the test. It connects to these daemons, informs them of their parameters, and coordinates them such that they start sending traffic only when their synchronization offset becomes lower than the required threshold. After the test is done, the packet logs are gathered by the orchestrator from each sender and its associated receiver, and saved on the local filesystem.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>prints the short help message and exits</dd> 
<dt>-F, --input-file &lt;PATH&gt;</dt> 
<dd>specify the path to the input orchestration file.</dd>
</dl> <h2>ORCHESTRATION FILE FORMAT</h2>
<p>The orchestration file has an INI-style format supporting multi-line statements, and with comments being delineated by the # character. Each section denotes an orchestration node, and the lines that follow have a “key = value” format that describe parameters for this node.</p>
<dl> 
<dt>host</dt> 
<dd>denotes the IP address through which the isochron daemon can be reached by the orchestrator.</dd> 
<dt>port</dt> 
<dd>denotes the TCP port through which the isochron daemon can be reached by the orchestrator.</dd> 
<dt>exec</dt> 
<dd>denotes the command to be executed by the isochron daemon. The syntax is identical to what would be specified as command line arguments to isochron-send. The expected behavior of a daemon in the role of a sender is also identical to that of a dedicated sender, with some exceptions. The --output-file is interpreted by the orchestrator, not by the daemon (therefore, files are saved on the orchestrator’s filesystem). Communication through the management socket does not take place between an orchestrated sender and its receiver. Instead, the orchestrator deduces the address and port of the receiver through the --client and --stats-port arguments of the sender, and connects by itself to the receiver. An orchestrated sender does not monitor sync status by itself and does not decide when to start sending test packets. Instead, these are controlled by the orchestrator.</dd>
</dl> <h2>EXAMPLES</h2>
<p>It is possible to orchestrate two senders running on hosts A (10.0.0.1) and B (10.0.0.2), sending towards two receivers both on host C (10.0.0.3), from a management node D, for the purpose of creating packet collisions and measuring the resulting latency.</p>
<p>The commands on nodes A and B are:</p>
<dl> 
 
<dd> <pre>ptp4l -i eth0 -2 -P --step_threshold 0.00002 &amp;
phc2sys -a -rr --step_threshold 0.00002 &amp;
isochron daemon
    </pre> </dd>
</dl>
<p>The commands on node C are:</p>
<dl> 
 
<dd> <pre>ptp4l -i eth0 -2 -P --step_threshold 0.00002 &amp;
phc2sys -a -rr --step_threshold 0.00002 &amp;
isochron rcv --interface eth0 --stats-port 5000 --etype 0xdead &amp;
isochron rcv --interface eth0 --stats-port 5001 --etype 0xdeaf &amp;
    </pre> </dd>
</dl>
<p>The commands on node D are (the double backslashes are to prevent the shell from interpreting them when creating the heredoc, the resulting file will have simple backslashes):</p>
<dl> 
 
<dd> <pre>cat &lt;&lt;- EOF &gt; orchestration.txt
[A]
host = 10.0.0.1
port = 5000
exec = isochron send \\
        --client 10.0.0.3 \\
        --stats-port 5000 \\
        --interface eth0 \\
        --num-frames 10 \\
        --base-time 0.000000000 \\
        --cycle-time 0.01 \\
        --frame-size 1500 \\
        --sync-threshold 100 \\
        --cpu-mask 0x1 \\
        --sched-fifo \\
        --sched-priority 98 \\
        --etype 0xdead \\
        --output-file isochron-host-a.dat
[B]
host = 10.0.0.2
port = 5000
exec = isochron send \\
        --client 10.0.0.3 \\
        --stats-port 5001 \\
        --interface eth0 \\
        --num-frames 10 \\
        --base-time 0.000000100 \\
        --cycle-time 0.01 \\
        --frame-size 1500 \\
        --sync-threshold 100 \\
        --cpu-mask 0x1 \\
        --sched-fifo \\
        --sched-priority 98 \\
        --etype 0xdeaf \\
        --output-file isochron-host-b.dat
EOF
isochron orchestrate --input-file orchestration.txt
isochron report --summary --input-file isochron-host-a.dat
isochron report --summary --input-file isochron-host-b.dat
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>isochron was written by Vladimir Oltean <a href="mailto:vladimir.oltean@nxp.com">vladimir.oltean@nxp.com</a></p> <h2>SEE ALSO</h2>
<p>isochron(8) isochron-send(8) isochron-daemon(8)</p> <h2>COMMENTS</h2>
<p>This man page was written using <a href="http://pandoc.org/">pandoc</a> by the same author.</p>
