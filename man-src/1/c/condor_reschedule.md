---

title: "condor_reschedule(1)"
name: "condor_reschedule"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_reschedule/"
description: "Update scheduling information to the central manager"
---

<p>condor_reschedule – HTCondor Manual</p>
<p>Update scheduling information to the central manager</p>

 <h2>SYNOPSIS</h2>
<p>condor_reschedule [-help | -version ]</p><p>condor_reschedule [-debug ] [-pool centralmanagerhostname[:portnumber]] [ -name hostname | hostname | -addr "&lt;a.b.c.d:port&gt;" | "&lt;a.b.c.d:port&gt;" | -constraint expression | -all ]</p><h2>DESCRIPTION</h2>
<p><i>condor_reschedule</i> updates the information about a set of machines' resources and jobs to the central manager. This command is used to force an update before viewing the current status of a machine. Viewing the status of a machine is done with the <i>condor_status</i> command. <i>condor_reschedule</i> also starts a new negotiation cycle between resource owners and resource providers on the central managers, so that jobs can be matched with machines right away. This can be useful in situations where the time between negotiation cycles is somewhat long, and an administrator wants to see if a job in the queue will get matched without waiting for the next negotiation cycle.</p>
<p>A new negotiation cycle cannot occur more frequently than every 20 seconds. Requests for new negotiation cycle within that 20 second window will be deferred until 20 seconds have passed since that last cycle.</p> <h2>OPTIONS</h2> <dl> 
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
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_reschedule</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>EXAMPLES</h2>
<p>To update the information on three named machines:</p> 
<pre>$ condor_reschedule robin cardinal bluejay
</pre>
<p>To reschedule on a machine within a pool other than the local pool, use the <b>-pool</b> option. The argument is the name of the central manager for the pool. Note that one or more machines within the pool must be specified as the targets for the command. This command reschedules the single machine named <b>cae17</b> within the pool of machines that has <b>condor.cae.wisc.edu</b> as its central manager:</p> 
<pre>$ condor_reschedule -pool condor.cae.wisc.edu -name cae17
</pre>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
