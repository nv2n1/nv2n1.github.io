---

title: "condor_job_router_info(1)"
name: "condor_job_router_info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_job_router_info/"
description: "Discover and display information related to job routing"
---

<p>condor_job_router_info – HTCondor Manual</p>
<p>Discover and display information related to job routing</p>
 <h2>SYNOPSIS</h2>
<p>condor_job_router_info [-help | -version ]</p><p>condor_job_router_info -config</p><p>condor_job_router_info -match-jobs -jobads inputfile [-ignore-prior-routing ]</p><p>condor_job_router_info -route-jobs outputfile -jobads inputfile [-ignore-prior-routing] [-log-steps]</p><h2>DESCRIPTION</h2>
<p><i>condor_job_router_info</i> displays information about job routing. The information will be either the available, configured routes or the routes for specified jobs. <i>condor_job_router_info</i> can also be used to simulate routing by supplying a job classad in a file. This can be used to test the router configuration offline.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Display HTCondor version information and exit.</dd> 
<dt><b>-config</b></dt> 
<dd>Display configured routes.</dd> 
<dt><b>-match-jobs</b></dt> 
<dd>For each job listed in the file specified by the <b>-jobads</b> option, display the first route found.</dd> 
<dt><b>-route-jobs</b> <i>filename</i></dt> 
<dd>For each job listed in the file specified by the <b>-jobads</b> option, apply the first route found and print the routed jobs to the specified output file. if <i>filename</i> is <b>-</b> the routed jobs are printed to <b>stdout</b>.</dd> 
<dt><b>-log-steps</b></dt> 
<dd>When used with the <b>-route-jobs</b> option, print each transform step as the job transforms are applied.</dd> 
<dt><b>-ignore-prior-routing</b></dt> 
<dd>For each job, remove any existing routing ClassAd attributes, and set attribute JobStatus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobStatus&quot;&gt; to the Idle state before finding the first route.</dd> 
<dt><b>-jobads</b> <i>filename</i></dt> 
<dd>Read job ClassAds from file <i>filename</i>. If <i>filename</i> is <b>-</b>, then read from <b>stdin</b>.</dd>
</dl>
<h2>EXIT STATUS</h2>
<p><i>condor_job_router_info</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
