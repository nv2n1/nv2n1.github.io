---
title: "ecaccess-file-mput(1)"
name: "ecaccess-file-mput"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-mput/"
description: "ecaccess-file-mput – Upload Multiple Local Files on the ECaccess File System at once"
---

<p>ecaccess-file-mput – Upload Multiple Local Files on the ECaccess File System at once</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-mput -version|-help|-manual</p><p>ecaccess-file-mput [-debug] [-progress] [-force] [-umask mode] [-bufsize length] source-local-file [...] target-ecaccess-directory</p><h2>DESCRIPTION</h2>
<p>Allow uploading Multiple Local Files on <i>target-ecaccess-directory</i> at once.</p>
<p>The <i>target-ecaccess-directory</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p>
<p>Please note this command is not recursive and will only upload plain-files (directories specified as <i>source-ecaccess-file</i> are ignored).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-local-file</i> <b>[</b><i>...</i><b>]</b></dt> 
<dd>The name(s) of the source File(s).</dd> 
<dt><i>target-ecaccess-directory</i></dt> 
<dd>The name of the target ECaccess Directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-progress</b></dt> 
<dd>Provide a progress meter on the standard terminal, allowing to monitor the file transmission in real-time. The progress bar is removed from the terminal when the transmission is done. This option is not supported and ignored on Windows platforms.</dd> 
<dt><b>-force</b></dt> 
<dd>Overrides the interactive mode and upload each file without prompting.</dd> 
<dt><b>-umask</b> <i>mode</i></dt> 
<dd>The user file-creation <i>mode</i> mask (umask) is used to determine the file permission for newly created files. The default value is 640.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to upload the files. The larger the buffer the smaller the number of http/s requests. By default a buffer of 10485760 bytes (10MB) is used.</dd> 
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
<p><b>ecaccess-file-mput</b> <i>$HOME</i><i>/*.txt</i> <i>home:/xyz/</i></p>
<p>Upload the local <i>$HOME</i><i>/*.txt</i> Files in the ECaccess $HOME directory of the user xyz.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
