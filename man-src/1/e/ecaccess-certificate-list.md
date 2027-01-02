---
title: "ecaccess-certificate-list(1)"
name: "ecaccess-certificate-list"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-certificate-list/"
description: "ecaccess-certificate-list – List Available Operations"
---

<p>ecaccess-certificate-list – List Available Operations</p> <h2>SYNOPSIS</h2>
<p>ecaccess-certificate-list -version|-help|-manual</p><p>ecaccess-certificate-list [-debug] [operation-name]</p><h2>DESCRIPTION</h2>
<p>List all the Operations which are available with the current Certificate (the one in your &quot;$HOME/.eccert.crt&quot; File). If a required Operation is expired then you should renew your Certificate with the <b>ecaccess-certificate-create</b> command. If you specify an <i>operation-name</i> on the command-line then the information for this Operation only will be displayed.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>&lt;operation-name&gt; (optional)</dt> 
<dd>The name of the Operation to retrieve the details.</dd>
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
<p><b>ecaccess-certificate-list</b></p>
<p>List all the Operations for your certificate.</p>
<p><b>ecaccess-certificate-list</b> <i>submitJob</i></p>
<p>List all the details for the Operation <i>submitJob</i> only.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-certificate-create</b> and <b>ecaccess</b>.</p>
