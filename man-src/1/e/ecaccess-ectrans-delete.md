---
title: "ecaccess-ectrans-delete(1)"
name: "ecaccess-ectrans-delete"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-ectrans-delete/"
description: "ecaccess-ectrans-delete – Delete ECtrans"
---

<p>ecaccess-ectrans-delete – Delete ECtrans</p> <h2>SYNOPSIS</h2>
<p>ecaccess-ectrans-delete -version|-help|-manual</p><p>ecaccess-ectrans-delete [-debug] ectrans-id</p><h2>DESCRIPTION</h2>
<p>Allow deleting the ECtrans transfer with the <i>ectrans-id</i> identifier from the ECtrans Spool.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ectrans-id</i></dt> 
<dd>The identifier of the ECtrans transfer to delete.</dd>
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
<p><b>ecaccess-ectrans-delete</b> <i>124356</i></p>
<p>Delete the ECtrans transfer with the identifier <i>124356</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-ectrans-list</b>, <b>ecaccess-ectrans-request</b>, <b>ecaccess-ectrans-restart</b> and <b>ecaccess</b>.</p>
