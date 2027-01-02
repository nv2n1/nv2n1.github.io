---
title: "ecaccess-association-put(1)"
name: "ecaccess-association-put"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-association-put/"
description: "ecaccess-association-put – Update/Create an Association"
---

<p>ecaccess-association-put – Update/Create an Association</p> <h2>SYNOPSIS</h2>
<p>ecaccess-association-put -version|-help|-manual</p><p>ecaccess-association-put [-debug] [-gateway name] [-password] source-file</p><h2>DESCRIPTION</h2>
<p>Allow updating or creating an ECtrans Association. If the name exists then the Association is updated. If it does not exists then a new Association is created. In order to get a template for a new Association please use the following command:</p>
<p><b>ecaccess-association-get -template</b> <i>association-name</i> <i>target-file</i></p>
<p>The <i>target-file</i> for the Association Descriptive File does not have to be the name of the Association itself. The name for the Association is specified in the <i>association-name</i> parameter.</p>
<p>When creating a new Association the <b>-password</b> option should be used to set the password (it can not be set in the Association Descriptive File as this would not be secure).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-file</i></dt> 
<dd>The name of the Association Descriptive File to upload.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gateway</b> <i>name</i></dt> 
<dd>This is the name of the ECaccess Gateway where the Association should be installed. It is by default the Gateway you are connected to. In order to get the name of your current Gateway you can use the <b>ecaccess-gateway-name</b> command. When using the commands at ECMWF the default Gateway is always &quot;boaccess.ecmwf.int&quot;.</dd> 
<dt><b>-password</b></dt> 
<dd>Allow prompting for a new password for the Association.</dd> 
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
<p><b>ecaccess-association-put -password</b> <i>./test</i></p>
<p>Push the Association described in the <i>./test</i> file of your current directory on your default Gateway. You will be also prompted for a new password.</p>
<p><b>ecaccess-association-put -gateway</b> <i>boaccess.ecmwf.int</i> <i>./test</i></p>
<p>Push the Association described in the <i>./test</i> file of your current directory on the <i>boaccess.ecmwf.int</i> Gateway.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-association-delete</b>, <b>ecaccess-association-get</b>, <b>ecaccess-association-list</b>, <b>ecaccess-association-protocol</b> and <b>ecaccess</b>.</p>
