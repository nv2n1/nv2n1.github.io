---
title: "Rex::Commands::Download(3)"
name: "rex-commands-download"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-download/"
description: "Rex::Commands::Download – Download remote files"
---

<p>Rex::Commands::Download – Download remote files</p> <h2>DESCRIPTION</h2>
<p>With this module you can download a remotefile via sftp, http and ftp from a host to your local computer.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p> <h2>SYNOPSIS</h2>
<pre><code> # sftp
 task "download", "remoteserver", sub {
   download "/remote/file", "localfile";
 };
 # http
 task "download2", sub {
   download "http://server/remote/file";
 };</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>download($remote, [$local])</h3>
<p>Perform a download. If no local file is specified it will download the file to the current directory.</p>

<pre> task &quot;download&quot;, &quot;remoteserver&quot;, sub {
   download &quot;/remote/file&quot;, &quot;localfile&quot;;
 };
 task &quot;download&quot;, sub {
   download &quot;http://www.rexify.org/index.html&quot;, &quot;localfile.html&quot;;
 };
</pre>
