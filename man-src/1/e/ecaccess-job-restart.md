---
title: "ecaccess-job-restart(1)"
name: "ecaccess-job-restart"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-job-restart/"
description: "ecaccess-job-restart – Restart an ECaccess Job"
---

<p>ecaccess-job-restart – Restart an ECaccess Job</p> <h2>SYNOPSIS</h2>
<p>ecaccess-job-restart -version|-help|-manual</p><p>ecaccess-job-restart [-debug] job-id</p><h2>DESCRIPTION</h2>
<p>If the job with identifier <i>job-id</i> fails, this command instruct ECaccess to rerun it.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>job-id</i></dt> 
<dd>The identifier of the ECaccess Job to restart.</dd>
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
<p><b>ecaccess-job-restart</b> <i>124356</i></p>
<p>Restart the ECaccess Job with the identifier <i>124356</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-job-delete</b>, <b>ecaccess-job-get</b>, <b>ecaccess-job-list</b>, <b>ecaccess-job-submit</b> and <b>ecaccess</b>.</p>
