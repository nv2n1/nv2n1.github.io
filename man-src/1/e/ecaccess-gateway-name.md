---
title: "ecaccess-gateway-name(1)"
name: "ecaccess-gateway-name"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-gateway-name/"
description: "ecaccess-gateway-name – Display the name of the default ECaccess Gateway"
---

<p>ecaccess-gateway-name – Display the name of the default ECaccess Gateway</p> <h2>SYNOPSIS</h2>
<p>ecaccess-gateway-name -version|-help|-manual</p><p>ecaccess-gateway-name [-debug]</p><h2>DESCRIPTION</h2>
<p>Display the Name of the Gateway you are connected to.</p>
<p>If you want to use another Gateway (e.g. a local Gateway) instead of the default boaccess.ecmwf.int Gateway then you can use the following environment parameters:</p>

<pre>  http_ecaccess=gateway.meteo.ms:9080
  https_ecaccess=gateway.meteo.ms:9443
</pre>
<p>(e.g. if your local ECaccess Gateway name is &quot;gateway.meteo.ms&quot; and you are using the default ECaccess http/s ports 9080/9443)</p> <h2>OPTIONS</h2>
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
<p><b>ecaccess-gateway-name</b></p>
<p>Display the name of the current ECaccess Gateway.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-gateway-list</b>, <b>ecaccess-gateway-connected</b>, <b>ecaccess</b>.</p>
