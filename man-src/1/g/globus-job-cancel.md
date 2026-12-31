---

title: "globus-job-cancel(1)"
name: "globus-job-cancel"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-cancel/"
description: "globus-job-cancel – Cancel a GRAM batch job"
---

<p>globus-job-cancel – Cancel a GRAM batch job</p> <h2>SYNOPSIS</h2>
<p>globus-job-cancel [-f | -force] [-q | -quiet] JOBID</p><p>globus-job-cancel [-help | -usage ] [ -version | -versions ]</p><h2>DESCRIPTION</h2>
<p>The <a href="/docs/linux/man/1-globus-job-cancel/">globus-job-cancel</a>(1) program cancels the job named by <i>JOBID</i>. Any cached files associated with the job will remain until <a href="/docs/linux/man/1-globus-job-clean/">globus-job-clean</a>(1) is executed for the job.</p>
<p>By default, globus-job-cancel prompts the user prior to canceling the job. This behavior can be overridden by specifying the <i>-f</i> or <i>-force</i> command-line options.</p> <h2>OPTIONS</h2>
<p><b>-help, -usage</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of the globus-job-cancel program to standard output.</p>
<p><b>-versions</b></p>
<p>Display the software version of the globus-job-cancel program including DiRT information to standard output.</p>
<p><b>-force, -f</b></p>
<p>Do not prompt to confirm job cancel and clean-up.</p>
<p><b>-quiet, -q</b></p>
<p>Do not print diagnostics for successful cancel. Implies <i>-f</i>.</p> <h2>ENVIRONMENT</h2>
<p>If the following variables affect the execution of globus-job-cancel.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
