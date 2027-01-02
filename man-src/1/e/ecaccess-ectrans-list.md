---
title: "ecaccess-ectrans-list(1)"
name: "ecaccess-ectrans-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-ectrans-list/"
description: "ecaccess-ectrans-list – List all ECtrans transfers"
---

<p>ecaccess-ectrans-list – List all ECtrans transfers</p> <h2>SYNOPSIS</h2>
<p>ecaccess-ectrans-list -version|-help|-manual</p><p>ecaccess-ectrans-list [-debug] [ectrans-id]</p><h2>DESCRIPTION</h2>
<p>List all the ECtrans transfers in the ECtrans Spool. When an <i>ectrans-id</i> is specified then the details for this transfer are displayed.</p>
<p>The Transfer statuses can have the following values:</p>
<dl> 
<dt><b>INIT</b></dt> 
<dd>Files are being transferred to the spool.</dd> 
<dt><b>COPY</b></dt> 
<dd>Files are being transferred to the remote site.</dd> 
<dt><b>WAIT</b></dt> 
<dd>Files are scheduled and waiting to be started.</dd> 
<dt><b>RETR</b></dt> 
<dd>File transfer will be retried.</dd> 
<dt><b>STOP</b></dt> 
<dd>Files have NOT been successfully transferred (error).</dd> 
<dt><b>DONE</b></dt> 
<dd>Files have been successfully transferred.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ectrans-id</i> (optional)</dt> 
<dd>The name of the ECtrans transfer to retrieve the details.</dd>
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
<p><b>ecaccess-ectrans-list</b> <i>124356</i></p>
<p>Give the informations concerning the ECtrans transfer <i>124356</i>.</p>
<p><b>ecaccess-ectrans-list</b></p>
<p>List all the ECtrans transfers in the Spool.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-ectrans-delete</b>, <b>ecaccess-ectrans-request</b>, <b>ecaccess-ectrans-restart</b> and <b>ecaccess</b>.</p>
