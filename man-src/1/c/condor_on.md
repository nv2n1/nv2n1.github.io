---

title: "condor_on(1)"
name: "condor_on"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_on/"
description: "condor_on – HTCondor Manual"
---

<p>condor_on – HTCondor Manual</p>
<p>Start up HTCondor daemons</p> <h2>SYNOPSIS</h2>
<p>condor_on [-help | -version ]</p><p>condor_on [-debug ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ] [-daemon daemonname]</p><h2>DESCRIPTION</h2>
<p><i>condor_on</i> starts up a set of the HTCondor daemons on a set of machines. This command assumes that the <i>condor_master</i> is already running on the machine. If this is not the case, <i>condor_on</i> will fail complaining that it cannot find the address of the master. The command <i>condor_on</i> with no arguments or with the <b>-daemon</b> <i>master</i> option will tell the <i>condor_master</i> to start up the HTCondor daemons specified in the configuration variable DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt;. If a daemon other than the <i>condor_master</i> is specified with the <b>-daemon</b> option, <i>condor_on</i> starts up only that daemon.</p>
<p>This command cannot be used to start up the <i>condor_master</i> daemon.</p>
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
<p>To begin running all daemons (other than <i>condor_master</i>) given in the configuration variable DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; on the local host:</p> 
<pre>$ condor_on
</pre>
<p>To start up only the <i>condor_negotiator</i> on two named machines:</p> 
<pre>$ condor_on  robin cardinal -daemon negotiator
</pre>
<p>To start up only a daemon within a pool of machines other than the local pool, use the <b>-pool</b> option. The argument is the name of the central manager for the pool. Note that one or more machines within the pool must be specified as the targets for the command. This command starts up only the <i>condor_schedd</i> daemon on the single machine named <b>cae17</b> within the pool of machines that has <b>condor.cae.wisc.edu</b> as its central manager:</p> 
<pre>$ condor_on -pool condor.cae.wisc.edu -name cae17 -daemon schedd
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_off, condor_restart, condor_reconfig, condor_vacate</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
