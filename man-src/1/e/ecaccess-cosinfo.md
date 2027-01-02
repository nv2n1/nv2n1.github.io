---
title: "ecaccess-cosinfo(1)"
name: "ecaccess-cosinfo"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-cosinfo/"
description: "ecaccess-cosinfo – Display ConsInfo from ECMWF"
---

<p>ecaccess-cosinfo – Display ConsInfo from ECMWF</p> <h2>SYNOPSIS</h2>
<p>ecaccess-cosinfo -version|-help|-manual</p><p>ecaccess-cosinfo [-debug]</p><h2>DESCRIPTION</h2>
<p>Cosinfo is the system used at ECMWF to provide computer operations system information, such as scheduled or unscheduled downtime of servers, applications or hardware.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>Display version number and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a brief help message and exits. =item <b>-manual</b> <p>Prints the manual page and exits.</p> </dd> 
<dt><b>-retry</b> <i>count</i></dt> 
<dd>Number of SSL connection retries per 5s to ECMWF. This parameter only apply to the initial SSL connection initiated by the command to the ECMWF server. It does not apply to all the subsequent requests made afteward as it is mainly targeting errors that can happen from time to time during the SSL handshake. Default is no retry.</dd> 
<dt><b>-debug</b></dt> 
<dd>Display the SOAP and SSL messages exchanged.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ecaccess</b>.</p>
