---

title: "condor_restart(1)"
name: "condor_restart"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_restart/"
description: "Restart a set of HTCondor daemons"
---

<p>condor_restart – HTCondor Manual</p>
<p>Restart a set of HTCondor daemons</p>
 <h2>SYNOPSIS</h2>
<p>condor_restart [-help | -version ]</p><p>condor_restart [-debug[:opts]] ] [-graceful | -fast | -peaceful | -drain ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ] [-daemon daemonname | -master] [-exec name] [-reason "reason-string"] [-request-id id] [-check expr] [-start expr]</p><h2>DESCRIPTION</h2>
<p><i>condor_restart</i> restarts a set of HTCondor daemons on a set of machines. The daemons will be put into a consistent state, killed, and then invoked anew.</p>
<p>If, for example, the <i>condor_master</i> needs to be restarted again with a fresh state, this is the command that should be used to do so. If the DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; variable in the configuration file has been changed, this command is used to restart the <i>condor_master</i> in order to see this change. The <i>condor_reconfigure</i> command cannot be used in the case where the DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; expression changes.</p>
<p>The command <i>condor_restart</i> with no arguments or with the <b>-daemon</b> <i>master</i> option will safely shut down all running jobs and all submitted jobs from the machine(s) being restarted, then shut down all the child daemons of the <i>condor_master</i>, and then restart the <i>condor_master</i>. This, in turn, will allow the <i>condor_master</i> to start up other daemons as specified in the DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; configuration file entry.</p>
<p>When restarting down all daemons including the <i>condor_master</i>, the <b>-exec</b> argument can be used to tell the master to run a configured MASTER_SHUTDOWN_&lt;Name&gt; &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_SHUTDOWN_&lt;Name&gt;&quot;&gt; script before it restarts.</p>
<p>When the <b>-drain</b> option is chosen, draining options can be specified by using the optional <b>-reason</b>, <b>-request-id</b>, <b>-check</b>, and <b>-start</b> arguments.</p>
<p>For security reasons of authentication and authorization, this command requires ADMINISTRATOR level of access.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-debug[:opts]</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>. The debug level can be set by specifying an optional <i>opts</i> value. Otherwise, the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt; sets the debug level.</dd> 
<dt><b>-graceful</b></dt> 
<dd>Gracefully shutdown daemons (the default) before restarting them</dd> 
<dt><b>-fast</b></dt> 
<dd>Quickly shutdown daemons before restarting them</dd> 
<dt><b>-peaceful</b></dt> 
<dd>Wait indefinitely for jobs to finish before shutting down daemons, prior to restarting them</dd> 
<dt><b>-drain</b></dt> 
<dd>Send a <i>condor_drain</i> command with the <i>-exit-on-completion</i> option to all <i>condor_startd</i> daemons that are managed by this master. Then wait for all <i>condor_startd</i> daemons to exit before restarting.</dd> 
<dt><b>-reason</b> <i>&quot;reason-string&quot;</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-reason</b> <i>&quot;reason-string&quot;</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-request-id</b> <i>id</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-request-id</b> <i>id</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-check</b> <i>expr</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-check</b> <i>expr</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-start</b> <i>expr</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-start</b> <i>expr</i> value for the <i>condor_drain</i> command.</dd> 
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
<dt><b>-master</b></dt> 
<dd>Restart the <i>condor_master</i> after shutting down all other daemons. This will have the effect of restarting all of the daemons.</dd> 
<dt><b>-exec</b> <i>name</i></dt> 
<dd>When used with <b>-master</b>, the <i>condor_master</i> will run the program configured as MASTER_SHUTDOWN_&lt;Name&gt; &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_SHUTDOWN_&lt;Name&gt;&quot;&gt; after shutting down all other daemons.</dd> 
<dt><b>-daemon</b> <i>daemonname</i></dt> 
<dd>Send the command to the named daemon. Without this option, the command is sent to the <i>condor_master</i> daemon.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_restart</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>To restart the <i>condor_master</i> and all its children on the local host:</p> 
<pre>$ condor_restart
</pre>
<p>To restart only the <i>condor_startd</i> on a named machine:</p> 
<pre>$ condor_restart -name bluejay -daemon startd
</pre>
<p>To restart a machine within a pool other than the local pool, use the <b>-pool</b> option. The argument is the name of the central manager for the pool. Note that one or more machines within the pool must be specified as the targets for the command. This command restarts the single machine named <b>cae17</b> within the pool of machines that has <b>condor.cae.wisc.edu</b> as its central manager:</p> 
<pre>$ condor_restart -pool condor.cae.wisc.edu -name cae17
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
