---
title: "ecaccess-file-mget(1)"
name: "ecaccess-file-mget"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-mget/"
description: "ecaccess-file-mget – Download Multiple ECaccess Files at once"
---

<p>ecaccess-file-mget – Download Multiple ECaccess Files at once</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-mget -version|-help|-manual</p><p>ecaccess-file-mget [-debug] [-progress] [-force] [-bufsize length] source-ecaccess-file [...] target-local-directory</p><h2>DESCRIPTION</h2>
<p>Allow downloading Multiple ECaccess Files at once in the specified <i>target-local-directory</i>.</p>
<p>Each <i>source-ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p>
<p>Please note this command is not recursive and will only download the plain-files in the <i>source-ecaccess-file</i> directory (sub-directories are ignored).</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-ecaccess-file</i> <b>[</b><i>...</i><b>]</b></dt> 
<dd>The name(s) of the source ECaccess File(s).</dd> 
<dt><i>target-local-directory</i></dt> 
<dd>The name of the target Local Directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-progress</b></dt> 
<dd>Provide a progress meter on the standard terminal, allowing to monitor the file transmission in real-time. The progress bar is removed from the terminal when the transmission is done. This option is not supported and ignored on Windows platforms.</dd> 
<dt><b>-force</b></dt> 
<dd>Overrides the interactive mode and download each file without prompting.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to download the files. The larger the buffer the smaller the number of http/s requests. By default a buffer of 1048576 bytes (1MB) is used.</dd> 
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
<p><b>ecaccess-file-mget</b> <i>'home:/xyz/bin/*.bin'</i> <i>$HOME</i><i>/bin</i></p>
<p>Download the <i>*.bin</i> Files in the $HOME/bin directory of the user xyz. The Files are downloaded in the local $HOME/bin directory.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
