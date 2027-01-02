---
title: "ecaccess-job-list(1)"
name: "ecaccess-job-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-job-list/"
description: "ecaccess-job-list – List all ECaccess Jobs"
---

<p>ecaccess-job-list – List all ECaccess Jobs</p> <h2>SYNOPSIS</h2>
<p>ecaccess-job-list -version|-help|-manual</p><p>ecaccess-job-list [-debug] [job-id]</p><h2>DESCRIPTION</h2>
<p>List all your ECaccess Jobs. When a <i>job-id</i> is specified then the details for this job are displayed.</p>
<p>The Job statuses can have the following values:</p>
<dl> 
<dt><b>INIT</b></dt> 
<dd>Jobs are being initialised</dd> 
<dt><b>STDBY</b></dt> 
<dd>Jobs are waiting for an event</dd> 
<dt><b>EXEC</b></dt> 
<dd>Jobs are running</dd> 
<dt><b>WAIT</b></dt> 
<dd>Jobs have been queued to the scheduler (e.g. LoadLeveler)</dd> 
<dt><b>RETR</b></dt> 
<dd>Jobs will be resubmitted</dd> 
<dt><b>STOP</b></dt> 
<dd>Jobs have NOT completed (error)</dd> 
<dt><b>DONE</b></dt> 
<dd>Jobs have successfully completed</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>job-id</i> (optional)</dt> 
<dd>The identifier of the ECaccess Job to retrieve the details.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>Display version number and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>-manual</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>ecaccess-job-list</b> <i>124356</i></p>
<p>Give the informations concerning the ECaccess Job with identifier <i>124356</i>.</p>
<p><b>ecaccess-job-list</b></p>
<p>List all your ECaccess Jobs in the spool.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-queue-list</b>, <b>ecaccess-job-delete</b>, <b>ecaccess-job-get</b>, <b>ecaccess-job-restart</b>, <b>ecaccess-job-submit</b> and <b>ecaccess</b>.</p>
