---
title: "Rex::Commands::Upload(3)"
name: "rex-commands-upload"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-upload/"
description: "Rex::Commands::Upload – Upload a local file to a remote server"
---

<p>Rex::Commands::Upload – Upload a local file to a remote server</p> <h2>DESCRIPTION</h2>
<p>With this module you can upload a local file via sftp to a remote host.</p> <h2>SYNOPSIS</h2>
<pre><code> task "upload", "remoteserver", sub {
   upload "localfile", "/remote/file";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>upload($local, $remote)</h3>
<p>Perform an upload. If $remote is a directory the file will be uploaded to that directory.</p>

<pre> task &quot;upload&quot;, &quot;remoteserver&quot;, sub {
   upload &quot;localfile&quot;, &quot;/path&quot;;
 };
</pre>
<p>This function supports the following hooks:</p>
<dl> 
<dt>before</dt> 
<dd>This gets executed before anything is done. All original parameters are passed to it. <p>The return value of this hook overwrites the original parameters of the function-call.</p> </dd> 
<dt>before_change</dt> 
<dd>This gets executed right before the new file is written. The local file name, and the remote file name are passed as parameters.</dd> 
<dt>after_change</dt> 
<dd>This gets executed right after the file was written. On top of the local file name, and the remote file name, any returned results are passed as parameters.</dd> 
<dt>after</dt> 
<dd>This gets executed right before the upload() function returns. All original parameters, and any results returned are passed to it.</dd>
</dl>
