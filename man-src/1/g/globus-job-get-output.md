---

title: "globus-job-get-output(1)"
name: "globus-job-get-output"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-get-output/"
description: "globus-job-get-output – Retrieve the output and error streams from a GRAM job"
---

<p>globus-job-get-output – Retrieve the output and error streams from a GRAM job</p> <h2>SYNOPSIS</h2>
<p>globus-job-get-output [ -r RESOURCE | -resource RESOURCE ] [OPTIONS] JOBID</p><p>globus-job-get-output [-help | -usage | -version | -versions ]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-job-get-output</b> program retrieves the output and error streams of the job named by <i>JOBID</i>. By default, <b>globus-job-get-output</b> will retrieve all output and error data from the job and display them to its own output and error streams. Other behavior can be controlled by using command-line options. The data retrieval is implemented by submitting another job which simply displays the contents of the first job’s output and error streams. By default this retrieval job is submitted to the default GRAM resource running on the same host as the job. This behavior can be controlled by specifying a particular resource manager contact string as the <i>RESOURCE</i> parameter to the <i>-r</i> or <i>-resource</i> option.</p> <h2>OPTIONS</h2>
<p><b>-help, -usage</b></p>
<p>Display a help message to standard error and exit.</p>
<p><b>-version</b></p>
<p>Display the software version of the <b>globus-job-get-output</b> program to standard output.</p>
<p><b>-versions</b></p>
<p>Display the software version of the <b>globus-job-get-output</b> program including DiRT information to standard output.</p>
<p><b>-resource </b><b></b><i>RESOURCE</i><b>, -r </b><b></b><i>RESOURCE</i></p>
<p>Submit the retrieval job to the resource named by <i>RESOURCE</i> instead of the default GRAM service on the same host as the job contact.</p>
<p><b>-out</b></p>
<p>Retrieve only the standard output stream of the job. The default is to retrieve both standard output and standard error.</p>
<p><b>-err</b></p>
<p>Retrieve only the standard error stream of the job. The default is to retrieve both standard output and standard error.</p>
<p><b>-tail </b><b></b><i>LINES</i><b>, -t </b><b></b><i>LINES</i></p>
<p>Print only the last <i>LINES</i> count lines of output from the data streams being retrieved. By default, the entire output and error file data is retrieved. This option can not be used along with the <i>-f</i> or <i>-follow</i> options.</p>
<p><b>-follow </b><b></b><i>LINES</i><b>, -f </b><b></b><i>LINES</i></p>
<p>Print the last <i>LINES</i> count lines of output from the data streams being retrieved and then wait until canceled, printing any subsequent job output that occurs. By default, the entire output and error file data is retrieved. This option can not be used along with the <i>-t</i> or <i>-tail</i> options.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globus-job-get-output</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
