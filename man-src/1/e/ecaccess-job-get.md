---
title: "ecaccess-job-get(1)"
name: "ecaccess-job-get"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-job-get/"
description: "ecaccess-job-get – Download a Job Output/Input/Error File"
---

<p>ecaccess-job-get – Download a Job Output/Input/Error File</p> <h2>SYNOPSIS</h2>
<p>ecaccess-job-get -version|-help|-manual</p><p>ecaccess-job-get [-debug] [-input|-error] [-bufsize length] job-id local-target-file</p><h2>DESCRIPTION</h2>
<p>Allow downloading the Job Output/Input/Error Files with identifier <i>job-id</i>.</p>
<p>The file is downloaded localy in the <i>local-target-file</i>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>job-id</i></dt> 
<dd>The identifier of the ECaccess Job to retrieve.</dd> 
<dt><i>local-target-file</i></dt> 
<dd>The name of the Local Target File.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-input</b></dt> 
<dd>By default the Job Output File is downloaded. Using this option allow downloading the Job Input File instead.</dd> 
<dt><b>-error</b></dt> 
<dd>By default the Job Output File is downloaded. Using this option allow downloading the Job Error File instead.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to download the file. The larger the buffer the smaller the number of http/s requests. By default a buffer of 524288 bytes (512KB) is used.</dd> 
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
<p><b>ecaccess-job-get</b> <i>124356</i> <i>./ecaccess-job-124356.output</i></p>
<p>Download the output of the ECaccess Job <i>124356</i> in the local <i>ecaccess-job-124356.output</i> file.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-job-delete</b>, <b>ecaccess-job-list</b>, <b>ecaccess-job-restart</b>, <b>ecaccess-job-submit</b> and <b>ecaccess</b>.</p>
