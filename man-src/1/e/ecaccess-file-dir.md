---
title: "ecaccess-file-dir(1)"
name: "ecaccess-file-dir"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecaccess-file-dir/"
description: "ecaccess-file-dir – List ECaccess Directory Contents"
---

<p>ecaccess-file-dir – List ECaccess Directory Contents</p> <h2>SYNOPSIS</h2>
<p>ecaccess-file-dir -version|-help|-manual</p><p>ecaccess-file-dir [-debug] [-long] [ecaccess-file]</p><h2>DESCRIPTION</h2>
<p>List information about <i>ecaccess-file</i> (the $HOME directory by default). Sort entries alphabetically.</p>
<p>The <i>ecaccess-file</i> is in the form [domain:][/user-id/]path. Please read the &quot;Shell commands -&gt; File Management&quot; section of the &quot;ecaccess&quot; guide for more information on the ECaccess File System.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ecaccess-file</i> (optional)</dt> 
<dd>The name of the ECaccess File/Directory to retrieve the details.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-long</b></dt> 
<dd>Print detailed information about each file.</dd> 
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
<p><b>ecaccess-file-dir</b></p>
<p>List information about each ECaccess File in the $HOME directory of the authenticated user.</p>
<p><b>ecaccess-file-dir</b> <i>home:/xyz/bin</i></p>
<p>List information about each ECaccess File in the $HOME/bin directory of the user xyz.</p>
<p><b>ecaccess-file-dir</b> <i>'home:/xyz/*.txt'</i></p>
<p>List information about each ECaccess File ending with &quot;.txt&quot; in the $HOME/bin directory of the user xyz.</p> <h2>SEE ALSO</h2>
<p><b>ecaccess-file-delete</b>, <b>ecaccess-file-get</b>, <b>ecaccess-file-mget</b>, <b>ecaccess-file-modtime</b>, <b>ecaccess-file-mput</b>, <b>ecaccess-file-rmdir</b>, <b>ecaccess-file-copy</b>, <b>ecaccess-file-chmod</b>, <b>ecaccess-file-mdelete</b>, <b>ecaccess-file-mkdir</b>, <b>ecaccess-file-move</b>, <b>ecaccess-file-put</b>, <b>ecaccess-file-size</b> and <b>ecaccess</b>.</p>
