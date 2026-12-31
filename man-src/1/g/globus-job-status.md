---

title: "globus-job-status(1)"
name: "globus-job-status"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-status/"
description: "globus-job-status – Check the status of a GRAM5 job"
---

<p>globus-job-status – Check the status of a GRAM5 job</p> <h2>SYNOPSIS</h2>
<p>globus-job-status JOBID</p><p>globus-job-status -help | -usage | -version | -versions</p><h2>DESCRIPTION</h2>
<p>The <b>globus-job-status</b> program checks the status of a GRAM job by sending a status request to the job manager contact for that job specified by the <i>JOBID</i> parameter. If successful, it will print the job status to standard output. The states supported by <b>globus-job-status</b> are:</p>
<p><b>PENDING</b></p>
<p>The job has been submitted to the LRM but has not yet begun execution.</p>
<p><b>ACTIVE</b></p>
<p>The job has begun execution.</p>
<p><b>FAILED</b></p>
<p>The job has failed.</p>
<p><b>SUSPENDED</b></p>
<p>The job is currently suspended by the LRM.</p>
<p><b>DONE</b></p>
<p>The job has completed.</p>
<p><b>UNSUBMITTED</b></p>
<p>The job has been accepted by GRAM, but not yet submitted to the LRM.</p>
<p><b>STAGE_IN</b></p>
<p>The job has been accepted by GRAM and is currently staging files prior to being submitted to the LRM.</p>
<p><b>STAGE_OUT</b></p>
<p>The job has completed execution and is currently staging files from the service node to other http, GASS, or GridFTP servers.</p> <h2>OPTIONS</h2>
<p>The full set of options to <b>globus-job-status</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of the <b>globus-job-status</b> program to standard output.</p>
<p><b>-versions</b></p>
<p>Display the software version of the <b>globus-job-status</b> program including DiRT information to standard output.</p> <h2>ENVIRONMENT</h2>
<p>If the following variables affect the execution of <b>globus-job-status</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>BUGS</h2>
<p>The <b>globus-job-status</b> program can not distinguish between the case of the job manager terminating for any reason and the job being in the DONE state.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-globusrun/">globusrun</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
