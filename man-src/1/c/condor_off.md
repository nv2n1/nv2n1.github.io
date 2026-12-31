---

title: "condor_off(1)"
name: "condor_off"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_off/"
description: "condor_off – HTCondor Manual"
---

<p>condor_off – HTCondor Manual</p>
<p>Shutdown HTCondor daemons</p>
 <h2>SYNOPSIS</h2>
<p>condor_off [-help | -version ]</p><p>condor_off [-graceful | -fast | -peaceful | -force-graceful | -drain ] [-annex name] [-debug[:opts] ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ] [-daemon daemonname | -master] [-exec name] [-reason "reason-string"] [-request-id id] [-check expr] [-start expr]</p><h2>DESCRIPTION</h2>
<p><i>condor_off</i> shuts down a set of the HTCondor daemons running on a set of one or more machines. By default, it does this cleanly, so that jobs have time to shut down.</p>
<p>The command <i>condor_off</i> without any arguments will shut down all daemons except <i>condor_master</i>, unless <b>-annex</b> <i>name</i> is specified. The <i>condor_master</i> can then handle both local and remote requests to restart the other HTCondor daemons if need be. To restart HTCondor running on a machine, see the <i>condor_on</i> command.</p>
<p>When the <b>-drain</b> option is chosen, draining options can be specified by using the optional <b>-reason</b>, <b>-request-id</b>, <b>-check</b>, and <b>-start</b> arguments.</p>
<p>With the <b>-daemon</b> <i>master</i> option, <i>condor_off</i> will shut down all daemons including the <i>condor_master</i>. Specification using the <b>-daemon</b> option will shut down only the specified daemon.</p>
<p>When shutting down all daemons including the <i>condor_master</i>, the <b>-exec</b> argument can be used to tell the master to run a configured MASTER_SHUTDOWN_&lt;Name&gt; &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_SHUTDOWN_&lt;Name&gt;&quot;&gt; script before it exits.</p>
<p>For security reasons of authentication and authorization, this command requires <b>ADMINISTRATOR</b> level of access.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-graceful</b></dt> 
<dd>The default. If jobs are running, wait for up to the configured grace period for them to finish, then exit</dd> 
<dt><b>-fast</b></dt> 
<dd>Quickly shutdown daemons, immediately evicting any running jobs. A minimum of the first two characters of this option must be specified, to distinguish it from the <b>-force-graceful</b> command.</dd> 
<dt><b>-peaceful</b></dt> 
<dd>Wait indefinitely for jobs to finish</dd> 
<dt><b>-force-graceful</b></dt> 
<dd>Force a graceful shutdown, even after issuing a <b>-peaceful</b> command. A minimum of the first two characters of this option must be specified, to distinguish it from the <b>-fast</b> command.</dd> 
<dt><b>-drain</b></dt> 
<dd>Send a <i>condor_drain</i> command with the <i>-exit-on-completion</i> option to all <i>condor_startd</i> daemons that are managed by this master. Then wait for all <i>condor_startd</i> daemons to exit before shutting down other daemons.</dd> 
<dt><b>-reason</b> <i>&quot;reason-string&quot;</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-reason</b> <i>&quot;reason-string&quot;</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-request-id</b> <i>id</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-request-id</b> <i>id</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-check</b> <i>expr</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-check</b> <i>expr</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-start</b> <i>expr</i></dt> 
<dd>Use with <b>-drain</b> to set a <b>-start</b> <i>expr</i> value for the <i>condor_drain</i> command.</dd> 
<dt><b>-annex</b> <i>name</i></dt> 
<dd>Turn off master daemons in the specified annex. By default this will result in the corresponding instances shutting down.</dd> 
<dt><b>-debug[:opts]</b></dt> 
<dd>Causes debugging information to be sent to <b>stderr</b>. The debug level can be set by specifying an optional <i>opts</i> value. Otherwise, the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt; sets the debug level.</dd> 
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
<dd>Shutdown the <i>condor_master</i> after shutting down all other daemons.</dd> 
<dt><b>-exec</b> <i>name</i></dt> 
<dd>When used with <b>-master</b>, the <i>condor_master</i> will run the program configured as MASTER_SHUTDOWN_&lt;Name&gt; &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_SHUTDOWN_&lt;Name&gt;&quot;&gt; after shutting down all other daemons.</dd> 
<dt><b>-daemon</b> <i>daemonname</i></dt> 
<dd>Send the command to the named daemon. Without this option, the command is sent to the <i>condor_master</i> daemon.</dd>
</dl>
<h2>GRACEFUL VS. PEACEFUL VS FAST</h2>
<p>A &quot;fast&quot; shutdown will cause the requested daemon to exit. Jobs running under a startd that is shutdown fast will be evicted. Jobs running on a schedd that is shutdown fast will be left running for their job lease duration (default of 20 minutes). (That is, assuming the corresponding startd is not also being shut down). If that schedd restarts before the job lease expires, it will reconnect to these running jobs and continue to run them, as long as the schedd and startd are running.</p>
<p>A &quot;graceful&quot; shutdown of a schedd is functionally the same as a &quot;fast&quot; shutdown of a schedd.</p>
<p>A &quot;graceful&quot; shutdown of a startd that has jobs running under it causes the startd to wait for the jobs to exit of their own accord, up to the MaxJobRetirementTime. After the MaxJobRetirementTime, the startd will evict any remaining running jobs and exit.</p>
<p>A &quot;peaceful&quot; shutdown of a startd or schedd will cause that daemon to wait indefinitely for all existing jobs to exit before shutting down. During this time, no new jobs will start.</p> <h2>EXIT STATUS</h2>
<p><i>condor_off</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>To shut down all daemons (other than <i>condor_master</i>) on the local host:</p> 
<pre>$ condor_off
</pre>
<p>To shut down only the <i>condor_collector</i> on three named machines:</p> 
<pre>$ condor_off  cinnamon cloves vanilla -daemon collector
</pre>
<p>To shut down daemons within a pool of machines other than the local pool, use the <b>-pool</b> option. The argument is the name of the central manager for the pool. Note that one or more machines within the pool must be specified as the targets for the command. This command shuts down all daemons except the <i>condor_master</i> on the single machine named <b>cae17</b> within the pool of machines that has <b>condor.cae.wisc.edu</b> as its central manager:</p> 
<pre>$ condor_off  -pool condor.cae.wisc.edu -name cae17
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
