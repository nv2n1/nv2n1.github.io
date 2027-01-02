---
title: "ecaccess-association-get(1)"
name: "ecaccess-association-get"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-association-get/"
description: "ecaccess-association-get – Get the Association Descriptive File"
---

<p>ecaccess-association-get – Get the Association Descriptive File</p> <h2>SYNOPSIS</h2>
<p>ecaccess-association-get -version|-help|-manual</p><p>ecaccess-association-get [-debug] [-gateway name] [-template] association-name target-file</p><h2>DESCRIPTION</h2>
<p>Get the Descriptive File for the ECtrans Association specified by the <i>association-name</i> parameter. Once downloaded, the <i>target-file</i> can be modified and processed through the <b>ecaccess-association-put</b> command.</p>
<p>When using the <b>-template</b> option, if the Association already exists in the ECaccess Gateway Database, then the command return with an error. In order to create a new Association similar to an existing one the <b>ecaccess-association-get</b> command can be used to retrieve the Descriptive File of the existing Association. The file can then be updated and pushed to the ECaccess Gateway Database with the <b>ecaccess-association-put</b> command.</p>
<p>An ECtrans Association Descriptive File contains parameters for ECtrans of the general form $name='value'. Each ECtrans Association has their own Descriptive File, and parameters in any given Descriptive File will be passed to the ECtrans container whenever a transfer is requested to the corresponding Association.</p>
<p>Blank lines and leading spaces and tabs are ignored when they do not occur in single quoted strings. Lines whose first non-space character is a pound-sign (#) are comments, and are ignored. Note that comments are not allowed on the same line as parameters and don't persist when the Descriptive File is retrieved from the Gateway (they might however be used when Descriptive Files are archived on your system).</p>
<p>The parameters are the following:</p>
<dl> 
<dt><i>active</i></dt> 
<dd>This is a boolean which indicate if the Association can be used by ECtrans or not (e.g. 'yes' or 'no'). You might want to deactivate an Association but still keep it in the ECaccess Gateway Database for later.</dd> 
<dt><i>comment</i></dt> 
<dd>This is a comment about your Association (e.g. 'Access to the archive system').</dd> 
<dt><i>grantedUserList</i></dt> 
<dd>This is the list of ECMWF user identifiers which are allowed (other that you) to use this Association. Multiple users should be separated by a column (e.g. 'abc,def,ghi').</dd> 
<dt><i>directory</i></dt> 
<dd>This is the directory where to download/upload the files from/to (e.g. '/tmp/data').</dd> 
<dt><i>hostName</i></dt> 
<dd>This is the name of the host to connect to (e.g. 'hostname.example.ms').</dd> 
<dt><i>login</i></dt> 
<dd>This is the login to use to connect to the host specified in the <i>hostName</i> parameter (e.g. 'anonymous').</dd> 
<dt><i>protocol</i></dt> 
<dd>This is the protocol ECtrans will use to connect to the host specified in the <i>hostName</i> parameter. The list of available protocols for a Gateway can be displayed with the <b>ecaccess-protocol-list</b> command (e.g. 'genericFtp').</dd> 
<dt><i>data</i></dt> 
<dd>This parameter can be split over multiple lines and contains various options for the <i>protocol</i> which have been selected for the Association (these options are passed verbatim to the Module which implement the <i>protocol</i>). In order to get the list of available options for a protocol please use the command <b>ecaccess-association-protocol</b> with the name of the <b>protocol</b>. The availabe options depends of the version of the ECaccess Gateway which is used to host the Association so it might be that some options are available for some Gateways and not available for others. An unknown option will be silently ignored by ECtrans. The format of an option is {protocol-shortname}.{option}={value} (e.g. ftp.port=&quot;21&quot; would set the port option of the genericFtp module to &quot;21&quot;). An example of this parameter is given in the EXAMPLES section below.</dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>association-name</i></dt> 
<dd>The name of the Association to retrieve the corresponding Descriptive File.</dd> 
<dt><i>target-file</i></dt> 
<dd>The name of the file where to download the Descriptive File.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-gateway</b> <i>name</i></dt> 
<dd>This is the name of the ECaccess Gateway where the Association is installed. It is by default the Gateway you are connected to. In order to get the name of your current Gateway you can use the <b>ecaccess-gateway-name</b> command. When using the commands at ECMWF the default Gateway is always &quot;boaccess.ecmwf.int&quot;.</dd> 
<dt><b>-template</b></dt> 
<dd>Allow creating a new Association Descriptive File for the <b>ecaccess-association-put</b> command. If the Association already exists then the command fails.</dd> 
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
<p><b>ecaccess-association-get -template</b> <i>test</i> <i>./test</i></p>
<p>Create a new Association Descriptive File for an Association named <i>test</i> and store it in your current directory (file <i>./test</i>). The file can then be edited and updated accordingly to your requirements.</p>
<p><b>ecaccess-association-put -password</b> <i>./test</i></p>
<p>Create the Association with the previously updated <i>./test</i> Association Descriptive File.</p>
<p><b>ecaccess-association-get -gateway</b> <i>boaccess.ecmwf.int</i> <i>ginko</i> <i>./ginko</i></p>
<p>Get the Descriptive File for the existing <i>ginko</i> Association on the <i>boaccess.ecmwf.int</i> Gateway.</p>
<p><b>ecaccess-association-put -gateway</b> <i>boaccess.ecmwf.int</i> <i>./ginko</i></p>
<p>Push the Association back (once updated).</p>
<p>This is an example of an Association Descriptive File:</p>

<pre>  ##############################################################
  # Main Parameters
  ##############################################################
  $active='yes'
  $comment='Access to the archive system'
  $grantedUserList='abc,def,jhi'
  $directory='/tmp/data'
  $hostName='hostname.example.ms'
  $login='anonymous'
  $protocol='genericFtp'
  ##############################################################
  # Data
  ##############################################################
  $data='
  ftp.mkdirs=&quot;yes&quot;
  ftp.passive=&quot;no&quot;
  ftp.port=&quot;21&quot;
  ftp.suffix=&quot;.tmp&quot;
  ftp.usetmp=&quot;yes&quot;'
</pre>
<p>Please note the multiple lines in the <i>data</i> parameter.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-association-delete</b>, <b>ecaccess-association-list</b>, <b>ecaccess-association-protocol</b>, <b>ecaccess-association-put</b> and <b>ecaccess</b>.</p>
