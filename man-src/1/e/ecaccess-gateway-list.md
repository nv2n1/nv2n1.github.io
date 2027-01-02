---
title: "ecaccess-gateway-list(1)"
name: "ecaccess-gateway-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-gateway-list/"
description: "ecaccess-gateway-list – List the ECaccess Gateways"
---

<p>ecaccess-gateway-list – List the ECaccess Gateways</p> <h2>SYNOPSIS</h2>
<p>ecaccess-gateway-list -version|-help|-manual</p><p>ecaccess-gateway-list [-debug] [gateway-name]</p><h2>DESCRIPTION</h2>
<p>List all the ECaccess Gateways. When a <i>gateway-name</i> is specified then the details for this Gateway are displayed.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>gateway-name</i> (optional)</dt> 
<dd>The name of the ECaccess Gateway to retrieve the details.</dd>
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
<p><b>ecaccess-gateway-list</b></p>
<p>List all the ECaccess Gateways.</p>
<p><b>ecaccess-gateway-list</b> <i>boaccess.ecmwf.int</i></p>
<p>List the details for the ECaccess Gateway <i>boaccess.ecmwf.int</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-gateway-name</b>, <b>ecaccess-gateway-connected</b>, <b>ecaccess</b>.</p>
