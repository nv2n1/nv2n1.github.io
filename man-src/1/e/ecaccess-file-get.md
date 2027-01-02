---
title: "ecaccess-file-get(1)"
name: "ecaccess-file-get"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-get/"
description: "ecaccess-file-get – Download an ECaccess File"
---

<p>ecaccess-file-get – Download an ECaccess File</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-get -version|-help|-manual</p><p>ecaccess-file-get [-debug] [-progress] [-offset number] [-bufsize length] source-ecaccess-file [target-local-file]</p><h2>DESCRIPTION</h2>
<p>Allow downloading the <i>source-ecaccess-file</i>. If no <i>target-local-file</i> is specified then the <i>source-ecaccess-file</i> name is used.</p>
<p>The <i>source-ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-ecaccess-file</i></dt> 
<dd>The name of the Source ECaccess File.</dd> 
<dt><i>target-local-file</i> (optional)</dt> 
<dd>The name of the Target Local File.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-progress</b></dt> 
<dd>Provide a progress meter on the standard terminal, allowing to monitor the file transmission in real-time. The progress bar is removed from the terminal when the transmission is done. This option is not supported and ignored on Windows platforms.</dd> 
<dt><b>-offset</b> <i>number</i></dt> 
<dd>Every open file has an associated file offset, which determines where the next read operation will start. This <i>number</i> is set to 0 by default.</dd> 
<dt><b>-bufsize</b> <i>length</i></dt> 
<dd>Specify the <i>length</i> of the buffer (in bytes) which is used to download the file. The larger the buffer the smaller the number of http/s requests. By default a buffer of 1048576 bytes (1MB) is used.</dd> 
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
<p><b>ecaccess-file-get -progress</b> <i>bin/a.out</i></p>
<p>Download the <i>a.out</i> File in the $HOME/bin directory of the authenticated user. The Target File Name is <i>a.out</i>. A progress bar is displayed during the transmission.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
