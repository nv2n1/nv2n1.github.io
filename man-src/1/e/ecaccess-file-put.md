---
title: "ecaccess-file-put(1)"
name: "ecaccess-file-put"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-put/"
description: "ecaccess-file-put – Upload a File on the ECaccess File System"
---

<p>ecaccess-file-put – Upload a File on the ECaccess File System</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-put -version|-help|-manual</p><p>ecaccess-file-put [-debug] [-progress] [-umask mode] [-offset number] [-bufsize length] source-local-file [target-ecaccess-file]</p><h2>DESCRIPTION</h2>
<p>Allow uploading <i>source-local-file</i> on the ECaccess File System. If no <i>target-ecaccess-file</i> is specified then the <i>source-local-file</i> name is used.</p>
<p>The <i>target-ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-local-file</i></dt> 
<dd>The name of the source Local File.</dd> 
<dt><i>target-ecaccess-file</i> (optional)</dt> 
<dd>The name of the target ECaccess File.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-progress</b></dt> 
<dd>Provide a progress meter on the standard terminal, allowing to monitor the file transmission in real-time. The progress bar is removed from the terminal when the transmission is done. This option is not supported and ignored on Windows platforms.</dd> 
<dt><b>-umask</b> <i>mode</i></dt> 
<dd>The user file-creation <i>mode</i> mask (umask) is used to determine the file permission for newly created files. The default value is 640.</dd> 
<dt><b>-offset</b> <i>number</i></dt> 
<dd>Every open file has an associated file offset, which determines where the next read operation will start. This <i>number</i> is set to 0 by default.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to upload the file. The larger the buffer the smaller the number of http/s requests. By default a buffer of 10485760 bytes (10MB) is used.</dd> 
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
<p><b>ecaccess-file-put</b> <i>$HOME</i><i>/bin/a.out</i></p>
<p>Upload the local <i>$HOME</i><i>/bin/a.out</i> File in the $HOME directory of the authenticated user. The Target File Name is <i>a.out</i>.</p>
<p><b>ecaccess-file-put</b> <i>$HOME</i><i>/bin/a.out</i> <i>c1a:/tmp/a2.out</i></p>
<p>Upload the local <i>$HOME</i><i>/bin/a.out</i> File in the tmp directory of c1a. The Target File Name is <i>a2.out</i>.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
