---

title: "condor_reconfig(1)"
name: "condor_reconfig"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_reconfig/"
description: "condor_reconfig – HTCondor Manual"
---

<p>condor_reconfig – HTCondor Manual</p>
<p>Reconfigure HTCondor daemons</p> <h2>SYNOPSIS</h2>
<p>condor_reconfig [-help | -version ]</p><p>condor_reconfig [-debug ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ] [-daemon daemonname]</p><h2>DESCRIPTION</h2>
<p><i>condor_reconfig</i> reconfigures all of the HTCondor daemons in accordance with the current status of the HTCondor configuration file(s). Once reconfiguration is complete, the daemons will behave according to the policies stated in the configuration file(s). The main exception is with the DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; variable, which will only be updated if the <i>condor_restart</i> command is used. Other configuration variables that can only be changed if the HTCondor daemons are restarted are listed in the HTCondor manual in the section on configuration. In general, <i>condor_reconfig</i> should be used when making changes to the configuration files, since it is faster and more efficient than restarting the daemons.</p>
<p>The command <i>condor_reconfig</i> with no arguments or with the <b>-daemon</b> <i>master</i> option will cause the reconfiguration of the <i>condor_master</i> daemon and all the child processes of the <i>condor_master</i>.</p>
<p>For security reasons of authentication and authorization, this command requires ADMINISTRATOR level of access.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-debug</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number</dd> 
<dt><b>-name</b> <i>hostname</i></dt> 
<dd>Send the command to a machine identified by <i>hostname</i></dd> 
<dt><b><i>hostname</i></b></dt> 
<dd>Send the command to a machine identified by <i>hostname</i></dd> 
<dt><b>-addr</b> <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dt> 
<dd>Send the command to a machine's master located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dd> 
<dt><b><i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></b></dt> 
<dd>Send the command to a machine located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Apply this command only to machines matching the given ClassAd <i>expression</i></dd> 
<dt><b>-all</b></dt> 
<dd>Send the command to all machines in the pool</dd> 
<dt><b>-daemon</b> <i>daemonname</i></dt> 
<dd>Send the command to the named daemon. Without this option, the command is sent to the <i>condor_master</i> daemon.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To reconfigure the <i>condor_master</i> and all its children on the local host:</p> 
<pre>$ condor_reconfig
</pre>
<p>To reconfigure only the <i>condor_startd</i> on a named machine:</p> 
<pre>$ condor_reconfig -name bluejay -daemon startd
</pre>
<p>To reconfigure a machine within a pool other than the local pool, use the <b>-pool</b> option. The argument is the name of the central manager for the pool. Note that one or more machines within the pool must be specified as the targets for the command. This command reconfigures the single machine named <b>cae17</b> within the pool of machines that has <b>condor.cae.wisc.edu</b> as its central manager:</p> 
<pre>$ condor_reconfig -pool condor.cae.wisc.edu -name cae17
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_restart, condor_on, condor_off, condor_config_val</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
