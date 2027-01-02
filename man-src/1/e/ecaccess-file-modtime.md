---
title: "ecaccess-file-modtime(1)"
name: "ecaccess-file-modtime"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-modtime/"
description: "ecaccess-file-modtime – Show the Last Modification Time of an ECaccess File"
---

<p>ecaccess-file-modtime – Show the Last Modification Time of an ECaccess File</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-modtime -version|-help|-manual</p><p>ecaccess-file-modtime [-debug] ecaccess-file</p><h2>DESCRIPTION</h2>
<p>Allow showing the Last Modification Time of <i>ecaccess-file</i>.</p>
<p>The <i>ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ecaccess-file</i></dt> 
<dd>The name of the ECaccess File to show the Last Modification Time.</dd>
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
<p><b>ecaccess-file-modtime</b> <i>bin/a.out</i></p>
<p>Display the Last Modification Time of the <i>a.out</i> File in the $HOME/bin directory of the authenticated user.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
