---
title: "ecaccess-association-protocol(1)"
name: "ecaccess-association-protocol"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-association-protocol/"
description: "ecaccess-association-protocol – List the supported ECtrans Protocols"
---

<p>ecaccess-association-protocol – List the supported ECtrans Protocols</p> <h2>SYNOPSIS</h2>
<p>ecaccess-association-protocol -version|-help|-manual</p><p>ecaccess-association-protocol [-debug] [-gateway name] [protocol-name]</p><h2>DESCRIPTION</h2>
<p>List all the ECtrans Protocols supported. When a <i>protocol-name</i> is specified then the details for this Protocol are displayed.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>protocol-name</i> (optional)</dt> 
<dd>The name of the ECtrans Protocol to retrieve the details.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gateway</b> <i>name</i></dt> 
<dd>This is the name of the ECaccess Gateway where to list the ECtrans Protocols supported. It is by default the Gateway you are connected to. In order to get the name of your current Gateway you can use the <b>ecaccess-gateway-name</b> command. When using the commands at ECMWF the default Gateway is always &quot;boaccess.ecmwf.int&quot;.</dd> 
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
<p><b>ecaccess-association-protocol</b></p>
<p>List all the ECtrans Protocols supported on your default Gateway.</p>
<p><b>ecaccess-association-protocol -gateway</b> <i>boaccess.ecmwf.int</i> <i>genericFtp</i></p>
<p>List the details/options of the Protocol <i>genericFtp</i> on the <i>boaccess.ecmwf.int</i> Gateway.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-association-delete</b>, <b>ecaccess-association-get</b>, <b>ecaccess-association-list</b>, <b>ecaccess-association-put</b> and <b>ecaccess</b>.</p>
