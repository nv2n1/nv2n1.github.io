---

title: "condor_pool_job_report(1)"
name: "condor_pool_job_report"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_pool_job_report/"
description: "generate report about all jobs that have run in the last 24 hours on all execute hosts"
---

<p>condor_pool_job_report – HTCondor Manual</p>
<p>generate report about all jobs that have run in the last 24 hours on all execute hosts</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_pool_job_report</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_pool_job_report</i> is a Linux-only tool that is designed to be run nightly using <i>cron</i>. It is intended to be run on the central manager, or another machine that has administrative permissions, and is able to fetch the <i>condor_startd</i> history logs from all of the <i>condor_startd</i> daemons in the pool. After fetching these logs, <i>condor_pool_job_report</i> then generates a report about job run times and mails it to administrators, as defined by configuration variable CONDOR_ADMIN &lt;href=&quot;../admin-manual/configuration/global.html#CONDOR_ADMIN&quot;&gt;.</p> <h2>EXIT STATUS</h2>
<p><i>condor_pool_job_report</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
