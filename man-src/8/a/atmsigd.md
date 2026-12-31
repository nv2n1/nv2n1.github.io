---
title: "atmsigd(8)"
name: "atmsigd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmsigd/"
description: "atmsigd – ATM signaling demon"
---

<p>atmsigd – ATM signaling demon</p> <h2>SYNOPSIS</h2>
<pre><code>atmsigd [-b] [-c config_file] [-d] [-D dump_dir] [-l logfile] [-m mode] [-n] [-q qos] [-t trace_length] [-u uni_version] [[itf.]vpi.vci [input output]]
atmsigd -V</code></pre><h2>DESCRIPTION</h2>
<p><b>atmsigd</b> implements the ATM UNI signaling protocol. Requests to establish, accept, or close ATM SVCs are sent from the kernel (using a comparably simple protocol) to the signaling demon, which then performs the dialog with the network.</p>
<p>Note that <b>atmsigd</b> is not able to accept or establish connections until the local ATM address of the interface is configured by <b>ilmid</b> or manually using <b>atmaddr</b>.</p>
<p>The default signaling VC (interface 0, VPI 0, VCI 5) can be overridden on the command line by specifying a different PVC address.</p>
<p>When overriding the default VC, optionally a pair of named pipes to use for communicating with the user of signaling can be specified. Normally, the kernel is the user of signaling and <b>atmsigd</b> opens a special socket for communication with it.</p>
<p>If <b>atmsigd</b> is killed, all system calls requiring interaction with it will return with an error and set <b>errno</b> to <b>EUNATCH</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Run in background (i.e. in a forked child process) after initializing.</dd> 
<dt><b>-c </b><i>config_file</i><b></b></dt> 
<dd>Use the specified configuration file instead of <b>/etc/atmsigd.conf</b> If an option is specified in the configuration file and on the command line, the command line has priority.</dd> 
<dt><b>-d</b></dt> 
<dd>Enables (lots of) debugging output. By default, <b>atmsigd</b> is comparably quiet.</dd> 
<dt><b>-D </b><i>dump_dir</i><b></b></dt> 
<dd>Specifies the directory to which <b>atmsigd</b> will write status and trace dumps. If <b>-D</b> is not specified, dumps are written to /var/tmp.</dd> 
<dt><b>-l </b><i>logfile</i><b></b></dt> 
<dd>Write diagnostic messages to the specified file. The special name <b>syslog</b> is used to send diagnostics to the system logger, <b>stderr</b> is used to send diagnostics to standard error. If <b>-l</b> is absent, the setting in <b>atmsigd.conf</b> is used. If <b>atmsigd</b> doesn't specify a destination either, messages are written to standard error.</dd> 
<dt><b>-m </b><i>mode</i><b></b></dt> 
<dd>Set the mode of operation. The following modes are available: <b>user</b> for the user side (the default), <b>network</b> for the network side (useful if you have two PCs but no switch), and <b>switch</b> for operation with a signaling relay in a switch.</dd> 
<dt><b>-n</b></dt> 
<dd>Prints addresses in numeric format only, i.e. no address to name translation is attempted.</dd> 
<dt><b>-q </b><i>qos</i><b></b></dt> 
<dd>Configures the signaling VC to use the specified quality of service (see <a href="/docs/linux/man/7-qos/">qos</a>(7) for the syntax). By default, UBR at link speed is used on the signaling VC.</dd> 
<dt><b>-t </b><i>trace_length</i><b></b></dt> 
<dd>Sets the number of entries that should be kept in the trace buffer. <b>-t 0</b> disables tracing. If <b>-t</b> is not specified, <b>atmsigd</b> uses a default of 20 trace entries.</dd> 
<dt><b>-u </b><i>uni_version</i><b></b></dt> 
<dd>Sets the signaling mode. The following modes are supported: <b>uni30</b> for UNI 3.0, <b>uni31</b> for UNI 3.1, <b>uni31+uni30</b> for UNI 3.1 with 3.0 compatibility, <b>uni40</b> for UNI 4.0, and <b>uni40+q.2963.1</b> for UNI 4.0 with Q.2963.1 peak cell rate renegotiation.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number of <b>atmsigd</b> on standard output and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/atmsigd.conf</b></dt> 
<dd>default configuration file</dd> 
<dt><b>/var/tmp/atmsigd.<i>pid</i><b>.status.</b><i>version</i><b></b></b></dt> 
<dd>default location of status dumps</dd> 
<dt><b>/var/tmp/atmsigd.<i>pid</i><b>.trace.</b><i>version</i><b></b></b></dt> 
<dd>default location of signaling trace dumps</dd>
</dl> <h2>DEBUGGING</h2>
<p>When receiving a <b>SIGUSR1</b> signal, <b>atmsigd</b> dumps the list of all internal socket descriptors. With <b>SIGUSR2</b>, it dumps the contents of the trace buffer. If a dump directory was set, dumps are written to files called <b>atmsigd.</b><i>pid</i><b>.status.</b><i>number</i> and <b>atmsigd.</b><i>pid</i><b>.trace.</b><i>number</i>, respectively, with <i>number</i> starting at zero and being incremented for every dump. If no dump directory is set, dumps are written to standard error.</p>
<p>Dumps are also generated whenever <b>atmsigd</b> detects a fatal error and terminates. No attempt is made to catch signals like <b>SIGSEGV</b>.</p> <h2>BUGS</h2>
<p>The generation of traces is a comparably slow process which may already take several seconds for only 100 trace entries. To generate a trace dump, <b>atmsigd</b> therefore forks a child process that runs in parallel to the signaling demon.</p> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmaddr/">atmaddr</a>(8), <a href="/docs/linux/man/4-atmsigd-conf/">atmsigd.conf</a>(4), <a href="/docs/linux/man/8-ilmid/">ilmid</a>(8), <a href="/docs/linux/man/7-qos/">qos</a>(7)</p>
