---

title: "condor_transfer_data(1)"
name: "condor_transfer_data"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_transfer_data/"
description: "Transfer spooled data for jobs submitted with the -spool option."
---

<p>condor_transfer_data – HTCondor Manual</p>
<p>Transfer spooled data for jobs submitted with the -spool option.</p>

 <h2>SYNOPSIS</h2>
<p>condor_transfer_data [-help | -version]</p><p>condor_transfer_data [-pool hostname[:portnumber] | -name scheddname | -addr "&lt;a.b.c.d:port&gt;"] [cluster... | cluster.proc... | user... | -constraint expression | -all]</p><h2>DESCRIPTION</h2>
<p><i>condor_transfer_data</i> causes HTCondor to transfer spooled data. It is meant to be used in conjunction with the <b>-spool</b> option of condor_submit, as in</p> 
<pre>$ condor_submit -spool mysubmitfile
</pre>
<p>Submission of a job with the <b>-spool</b> option causes HTCondor to spool all input files, the job event log, and any proxy across a connection to the machine where the <i>condor_schedd</i> daemon is running. After spooling these files, the machine from which the job is submitted may disconnect from the network or modify its local copies of the spooled files.</p>
<p>When the job finishes, the job has JobStatus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobStatus&quot;&gt; = 4, meaning that the job has completed. The output of the job is spooled, and <i>condor_transfer_data</i> retrieves the output of the completed job.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-pool</b> <i>hostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number.</dd> 
<dt><b>-name</b> <i>scheddname</i></dt> 
<dd>Send the command to a machine identified by <i>scheddname</i>.</dd> 
<dt><b>-addr</b> <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i></dt> 
<dd>Send the command to a machine located at <i>&quot;&lt;a.b.c.d:port&gt;&quot;</i>.</dd> 
<dt><b><i>cluster</i></b></dt> 
<dd>Transfer spooled data belonging to the specified cluster.</dd> 
<dt><b><i>cluster.proc</i></b></dt> 
<dd>Transfer spooled data belonging to a specific job in the cluster.</dd> 
<dt><b><i>user</i></b></dt> 
<dd>Transfer spooled data belonging to the specified user.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>Transfer spooled data for jobs which match the job ClassAd expression constraint.</dd> 
<dt><b>-all</b></dt> 
<dd>Transfer all spooled data.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Transfer output for all jobs in cluster 123:</p> 
<pre>$ condor_transfer_data 123
</pre>
<p>Transfer output for a specific job:</p> 
<pre>$ condor_transfer_data 123.4
</pre>
<p>Transfer output for all jobs belonging to user alice:</p> 
<pre>$ condor_transfer_data alice
</pre>
<p>Transfer output for all completed spooled jobs:</p> 
<pre>$ condor_transfer_data -all
</pre>
<h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>SEE ALSO</h2>
<p>condor_submit, condor_q, condor_tail</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
