---
title: "ecaccess-job-delete(1)"
name: "ecaccess-job-delete"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-job-delete/"
description: "ecaccess-job-delete – Delete an ECaccess Job"
---

<p>ecaccess-job-delete – Delete an ECaccess Job</p> <h2>SYNOPSIS</h2>
<p>ecaccess-job-delete -version|-help|-manual</p><p>ecaccess-job-delete [-debug] job-id</p><h2>DESCRIPTION</h2>
<p>Allow deleting the ECaccess Job with the identifier <i>job-id</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>job-id</i></dt> 
<dd>The identifier of the ECaccess Job to delete.</dd>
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
<p><b>ecaccess-job-delete</b> <i>124356</i></p>
<p>Delete the Job with the identifier <i>124356</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-job-get</b>, <b>ecaccess-job-list</b>, <b>ecaccess-job-restart</b>, <b>ecaccess-job-submit</b> and <b>ecaccess</b>.</p>
