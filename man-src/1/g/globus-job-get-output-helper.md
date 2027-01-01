---
title: "globus-job-get-output-helper(1)"
name: "globus-job-get-output-helper"
section: "1"
letter: "g"
url: "/docs/linux/man/1-globus-job-get-output-helper/"
description: "globus-job-get-output-helper – Display the output or error stream from a GRAM job"
---

<p>globus-job-get-output-helper – Display the output or error stream from a GRAM job</p> <h2>SYNOPSIS</h2>
<p>globus-job-get-output-helper TAG JOBID { stdout | stderr } { no | LINES } { no | LINES } URL</p><p>globus-job-get-output-helper -help | -h | -usage</p><h2>DESCRIPTION</h2>
<p>The <b>globus-job-get-output-helper</b> program is an internal interface used by the <b>globus-job-get-output</b> program to copy output back to a GASS server. This program is submitted via the <b>globusrun</b> command and executes <b>globus-url-copy</b> to transfer the data.</p>
<p>The invocation to this command is created in the RSL arguments by the <b>globus-job-get-output</b> program. The arguments are positional and may change in future releases. Their meaning is</p>

<p>1.GASS cache tag for the output file</p>

<p>2.GRAM job id</p>

<p>3.Stream to transfer (stdout or stderr)</p>

<p>4.Number of lines to include (from the end of the file) for one time processing or no</p>

<p>5.Number of lines to include (from the end of the file) for tail -f processing or literal no</p>

<p>6.GASS server URL to send the data to</p> <h2>OPTIONS</h2>
<p>The full set of options to <b>globus-job-get-output-helper</b> are:</p>
<p><b>-help, -h, -usage</b></p>
<p>Display a help message to standard output and exit.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globus-job-get-output-helper</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to proxy credential.</p>
<p><b>X509_CERT_DIR</b></p>
<p>Path to trusted certificate directory.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
