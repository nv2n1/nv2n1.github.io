---
title: "ecaccess-file-copy(1)"
name: "ecaccess-file-copy"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-copy/"
description: "ecaccess-file-copy – Copy an ECaccess File"
---

<p>ecaccess-file-copy – Copy an ECaccess File</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-copy -version|-help|-manual</p><p>ecaccess-file-copy [-debug] [-erase] source-ecaccess-file target-ecaccess-file</p><h2>DESCRIPTION</h2>
<p>Copy the <i>source-ecaccess-file</i> to the <i>target-ecaccess-file</i>.</p>
<p>The <i>source-ecaccess-file</i> and <i>target-ecaccess-file</i> are in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-ecaccess-file</i></dt> 
<dd>The source ECaccess File name for the copy.</dd> 
<dt><i>target-ecaccess-file</i></dt> 
<dd>the target ECaccess File name for the copy.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-erase</b></dt> 
<dd>Delete the source file once the copy has completed successfully. By default the source file is not deleted.</dd> 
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
<p><b>ecaccess-file-copy</b> <i>ec:bin/a.out</i> <i>c1a:/c1a/tmp/systems/xyz/a.out</i></p>
<p>Copy the <i>a.out</i> File in the ECFS bin directory of the authenticated user to the &quot;/c1a/tmp/systems/xyz&quot; directory on c1a.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
