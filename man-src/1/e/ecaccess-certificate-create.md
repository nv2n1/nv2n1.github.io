---
title: "ecaccess-certificate-create(1)"
name: "ecaccess-certificate-create"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-certificate-create/"
description: "ecaccess-certificate-create – Create Certificate for the ECtools"
---

<p>ecaccess-certificate-create – Create Certificate for the ECtools</p> <h2>SYNOPSIS</h2>
<p>ecaccess-certificate-create -version|-help|-manual</p><p>ecaccess-certificate-create [-debug] [user-id]</p><h2>DESCRIPTION</h2>
<p>This command allow creating a Certificate with your ECMWF User Identifier and Security Token. The Certificate is required to use the ECtools. It is stored in your home directory ($HOME/.eccert.crt). If you don't specify your ECMWF User Identifier on the command-line then you will be prompted for it.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>user-id</i> (optional)</dt> 
<dd>The ECMWF User Identifier to use.</dd>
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
<p><b>ecaccess-certificate-create</b> <i>xyz</i></p>
<p>Create a new ECaccess Certificate for the ECMWF User Identifier <i>xyz</i> and store it in the &quot;$HOME/.eccert.crt&quot; File.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-certificate-list</b> and <b>ecaccess</b>.</p>
