---
title: "ecaccess-gateway-connected(1)"
name: "ecaccess-gateway-connected"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-gateway-connected/"
description: "ecaccess-gateway-connected – Display the ECaccess Gateway Connection Status"
---

<p>ecaccess-gateway-connected – Display the ECaccess Gateway Connection Status</p> <h2>SYNOPSIS</h2>
<p>ecaccess-gateway-connected -version|-help|-manual</p><p>ecaccess-gateway-connected [-debug]</p><h2>DESCRIPTION</h2>
<p>Display the connection status of the ECaccess Gateway you are connected to.</p> <h2>OPTIONS</h2>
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
<p><b>ecaccess-gateway-connected</b></p>
<p>Display the connection status of the current ECaccess Gateway.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-gateway-list</b>, <b>ecaccess-gateway-name</b>, <b>ecaccess</b>.</p>
