---
title: "condor_set_shutdown(1)"
name: "condor_set_shutdown"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_set_shutdown/"
description: "condor_set_shutdown – HTCondor Manual"
---

<p>condor_set_shutdown – HTCondor Manual</p>
<p>Set a program to execute upon <i>condor_master</i> shut down</p>
 <h2>SYNOPSIS</h2>
<p>condor_set_shutdown [-help | -version ]</p><p>condor_set_shutdown -exec programname [-debug ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ]</p><h2>DESCRIPTION</h2>
<p><i>condor_set_shutdown</i> sets a program (typically a script) to execute when the <i>condor_master</i> daemon shuts down. The <b>-exec</b> <i>programname</i> argument is required, and specifies the program to run. The string <i>programname</i> must match the string that defines <b>Name</b> in the configuration variable MASTER_SHUTDOWN_&lt;Name&gt; &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_SHUTDOWN_&lt;Name&gt;&quot;&gt; in the <i>condor_master</i> daemon's configuration. If it does not match, the <i>condor_master</i> will log an error and ignore the request.</p>
<p>For security reasons of authentication and authorization, this command requires ADMINISTRATOR level of access.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-exec</b> <i>name</i></dt> 
<dd>Select the program the master should exec the next time it shuts down. The master will run the program configured as <b>MASTER_SHUTDOWN_&lt;name&gt;</b> from the configuration of the <i>condor_master</i>.</dd> 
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
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_set_shutdown</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>To have all <i>condor_master</i> daemons run the program <i>/bin/reboot</i> upon shut down, configure the <i>condor_master</i> to contain a definition similar to:</p> 
<pre>MASTER_SHUTDOWN_REBOOT = /sbin/reboot
</pre>
<p>where <b>REBOOT</b> is an invented name for this program that the <i>condor_master</i> will execute. On the command line, run</p> 
<pre>$ condor_set_shutdown -exec reboot -all
$ condor_off -graceful -all
</pre>
<p>where the string reboot matches the invented name.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
