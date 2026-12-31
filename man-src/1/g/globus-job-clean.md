---

title: "globus-job-clean(1)"
name: "globus-job-clean"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-clean/"
description: "globus-job-clean – Cancel and clean up a GRAM batch job"
---

<p>globus-job-clean – Cancel and clean up a GRAM batch job</p> <h2>SYNOPSIS</h2>
<p>globus-job-clean [OPTIONS] JOBID</p><p>globus-job-clean [ -help | -usage | -version | -versions ]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-job-clean</b> program cancels the job named by <i>JOBID</i> if it is still running, and then removes any cached files on the GRAM service node related to that job. In order to do the file clean up, it submits a job which removes the cache files. By default this cleanup job is submitted to the default GRAM resource running on the same host as the job. This behavior can be controlled by specifying a resource manager contact string as the parameter to the <i>-r</i> or <i>-resource</i> option.</p>
<p>By default, <b>globus-job-clean</b> prompts the user prior to canceling the job. This behavior can be overridden by specifying the <i>-f</i> or <i>-force</i> command-line options.</p> <h2>OPTIONS</h2>
<p><b>-help, -usage</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of the <b>globus-job-clean</b> program to standard output.</p>
<p><b>-versions</b></p>
<p>Display the software version of the <b>globus-job-clean</b> program including DiRT information to standard output.</p>
<p><b>-resource </b><b></b><i>RESOURCE</i><b>, -resource </b><b></b><i>RESOURCE</i></p>
<p>Submit the clean-up job to the resource named by <i>RESOURCE</i> instead of the default GRAM service on the same host as the job contact.</p>
<p><b>-force, -f</b></p>
<p>Do not prompt to confirm job cancel and clean-up.</p>
<p><b>-quiet, -q</b></p>
<p>Do not print diagnostics for successful clean-up. Implies <i>-f</i>.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globus-job-clean</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
