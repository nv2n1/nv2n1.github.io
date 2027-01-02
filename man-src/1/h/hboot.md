---
title: "hboot(1)"
name: "hboot"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hboot/"
description: "hboot – Start LAM on the local node."
---

<p>hboot – Start LAM on the local node.</p> <h2>SYNOPSIS</h2>
<pre><code>hboot [-dhstvNV] [-c conf] [-I inet_topo] [-R rtr_topo]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Turn on debugging. This implies -v.</dd> 
<dt><b>-h</b></dt> 
<dd>Print the command help menu.</dd> 
<dt><b>-s</b></dt> 
<dd>Close stdio of child processes.</dd> 
<dt><b>-t</b></dt> 
<dd>Terminate (tkill(1)) any previous LAM session before starting.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-N</b></dt> 
<dd>Go through the motions but do not actually take any action.</dd> 
<dt><b>-V</b></dt> 
<dd>Format and print the process schema.</dd> 
<dt><b>-c conf</b></dt> 
<dd>Use conf as the process schema.</dd> 
<dt><b>-I inet_topo</b></dt> 
<dd>Set the $inet_topo variable in the process schema.</dd> 
<dt><b>-R rtr_topo</b></dt> 
<dd>Set the $rtr_topo variable in the process schema.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Most MPI users will probably not need to use the <i>hboot</i> command; see lamboot(1).</p>
<p>The <i>hboot</i> tool can be understood as a generic utility that starts multiple processes on the local node, based on information in a process schema. It is not restricted to starting LAM. It is part of the startup sequence preformed by lamboot(1).</p>
<p>A process schema is a description of the processes which constitute the operating system on a given node. Naturally, the process schema used by <i>hboot</i> should be the one that describes LAM on a node. The grammar of the process schema is described in conf(5).</p>
<p>When starting LAM on a remote machine using <a href="/docs/linux/man/1-rsh/">rsh</a>(1), the open file descriptors of the processes started by <i>hboot</i> must be closed in order for <a href="/docs/linux/man/1-rsh/">rsh</a>(1) to exit. This is done by using the <i>-s</i> option. The <i>-t</i> option can be used to force a tkill(1) on the machine before attempting to start LAM. This feature is used by lamboot(1) to handle the case where a user might start a machine a second time without using lamwipe(1) to terminate the previous LAM session.</p>
<p>The <i>-I</i> and <i>-R</i> options set their respective variables to the given values. The $inet_topo variable is typically used by the LAM Internet datalinks that communicate with other nodes. The $rtr_topo variable is passed to the LAM router that handles network and topology information. The variables can also be set in the process schema file (see conf(5)) but their values are overridden by the command line options.</p>
<p>When LAM is started, the kernel records all processes that attach to it, including all the processes in the process schema. It is the job of tkill(1) to use this information to remove these processes from the node.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hboot -v</dt> 
<dd>Start LAM on the local node with the default process schema. Report about every step as it is done.</dd> 
<dt>hboot -c myconfig</dt> 
<dd>Boot the local node with the custom process schema, <i>myconfig</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>laminstalldir/etc/lam-conf.lamd</dt> 
<dd>default node process schema, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed</dd> 
<dt>laminstalldir/etc/lam7.1.4helpfile</dt> 
<dd>Default location for help file for diagnostic messages that <i>hboot</i> may generate.</dd> 
<dt>/tmp/lam-$USER@hostname</dt> 
<dd>kill file for the LAM session on machine hostname, where $USER is the userid.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Using <a href="/docs/linux/man/1-ps/">ps</a>(1) after <i>hboot</i> will display, among others, the LAM processes that have been started. They may be killed one by one with <a href="/docs/linux/man/1-kill/">kill</a>(1), or all at once by killing the LAM kernel process with a HUP signal. The preferred method is to use the LAM tool tkill(1) which should kill them all at once, and also remove the kill file. New users should make liberal use of <a href="/docs/linux/man/1-ps/">ps</a>(1) to gain confidence that the system is working properly. In a disaster, <a href="/docs/linux/man/1-ps/">ps</a>(1) and <a href="/docs/linux/man/1-kill/">kill</a>(1) are your only hope of recovery.</p> <h2>SEE ALSO</h2>
<p>lamboot(1), tkill(1), conf(5), lam-helpfile(5)</p>
