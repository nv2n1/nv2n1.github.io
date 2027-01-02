---
title: "ecaccess-file-chmod(1)"
name: "ecaccess-file-chmod"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-chmod/"
description: "ecaccess-file-chmod – Change ECaccess File Mode Bits"
---

<p>ecaccess-file-chmod – Change ECaccess File Mode Bits</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-chmod -version|-help|-manual</p><p>ecaccess-file-chmod [-debug] mode ecaccess-file</p><h2>DESCRIPTION</h2>
<p>Allow changing the ECaccess File Mode Bits of the given <i>ecaccess-file</i> according to <i>mode</i>, which is an octal number representing the bit pattern for the new mode bits.</p>
<p>The <i>ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>mode</i></dt> 
<dd>Octal number representing the bit pattern for the new mode bits (e.g. 0600).</dd> 
<dt><i>ecaccess-file</i></dt> 
<dd>The name of the ECaccess File to change the File Mode Bits.</dd>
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
<p><b>ecaccess-file-chmod</b> <i>0700</i> <i>ec:bin/a.out</i></p>
<p>Change the File Mode Bits to Read and Write for owner and Read for everybody else on a File in the bin directory of the ECFS directory of the authenticated user.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
