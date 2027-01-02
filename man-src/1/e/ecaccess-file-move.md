---
title: "ecaccess-file-move(1)"
name: "ecaccess-file-move"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-move/"
description: "ecaccess-file-move – Move or Rename ECaccess Files"
---

<p>ecaccess-file-move – Move or Rename ECaccess Files</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-move -version|-help|-manual</p><p>ecaccess-file-move [-debug] source-ecaccess-file target-ecaccess-file</p><h2>DESCRIPTION</h2>
<p>Allow moving an ECaccess File. When the move occurs within the same ECaccess File System then it is a rename. When the move occurs across two different ECaccess File Systems then first a copy is done and then a delete of the original file is done (e.g. similar to ecaccess-file-copy ... -erase).</p>
<p>The <i>source-ecaccess-file</i> and <i>target-ecaccess-file</i> are in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source-ecaccess-file</i></dt> 
<dd>The source ECaccess File name.</dd> 
<dt><i>target-ecaccess-file</i></dt> 
<dd>The target ECaccess File name.</dd>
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
<p><b>ecaccess-file-move</b> <i>ec:test1.txt</i> <i>ec:test2.txt</i></p>
<p>Rename the <i>test1.txt</i> file in the ECFS directory of the authenticated user in <i>test2.txt</i>.</p>
<p><b>ecaccess-file-move</b> <i>ec:test1.txt</i> <i>home:test2.txt</i></p>
<p>Copy the <i>test1.txt</i> file from the ECFS directory of the authenticated user to the <i>test2.txt</i> file in the $HOME directory of the authenticated user, then delete the <i>test1.txt</i> file from ECFS.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-dir</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
