---

title: "condor_sos(1)"
name: "condor_sos"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_sos/"
description: "Issue a command that will be serviced with a higher priority"
---

<p>condor_sos – HTCondor Manual</p>
<p>Issue a command that will be serviced with a higher priority</p>
 <h2>SYNOPSIS</h2>
<p>condor_sos [-help | -version ]</p><p>condor_sos [-debug ] [-timeoutmult value] condor_command</p><h2>DESCRIPTION</h2>
<p><i>condor_sos</i> sends the <i>condor_command</i> in such a way that the command is serviced ahead of other waiting commands. It appears to have a higher priority than other waiting commands.</p>
<p><i>condor_sos</i> is intended to give administrators a way to query the <i>condor_schedd</i> and <i>condor_collector</i> daemons when they are under such a heavy load that they are not responsive.</p>
<p>There must be a special command port configured, in order for a command to be serviced with priority. The <i>condor_schedd</i> and <i>condor_collector</i> always have the special command port. Other daemons require configuration by setting configuration variable &lt;SUBSYS&gt;_SUPER_ADDRESS_FILE &lt;href=&quot;../admin-manual/configuration/global.html#&lt;SUBSYS&gt;_SUPER_ADDRESS_FILE&quot;&gt;.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-debug</b></dt> 
<dd>Print extra debugging information as the command executes.</dd> 
<dt><b>-timeoutmult</b> <i>value</i></dt> 
<dd>Multiply any timeouts set for the command by the integer <i>value</i>.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>The example command</p> 
<pre>$ condor_sos -timeoutmult 5 condor_hold -all
</pre>
<p>causes the <b>condor_hold -all</b> command to be handled by the <i>condor_schedd</i> with priority over any other commands that the <i>condor_schedd</i> has waiting to be serviced. It also extends any set timeouts by a factor of 5.</p> <h2>EXIT STATUS</h2>
<p><i>condor_sos</i> will exit with the value 1 on error and with the exit value of the invoked command when the command is successfully invoked.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
