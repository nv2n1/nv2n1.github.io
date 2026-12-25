---

title: "lftpget(1)"
name: "lftpget"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lftpget/"
description: "lftpget – get a file with lftp(1)"
---

<p>lftpget – get a file with <a href="/docs/linux/man/1-lftp/">lftp</a>(1)</p>
 <h2>SYNOPSIS</h2>
<pre><code>lftpget [-c] [-d] [-v] URL [URL...]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>lftpget</b> command.</p>
<p><b>lftpget</b> is a shell script for downloading by URL, it calls `lftp -c'. It supports the same set of protocols as lftp does, including ftp, http, fish, sftp.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Continue a previous download.</dd> 
<dt><b>-d</b></dt> 
<dd>Debug output.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose messages.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lftp/">lftp</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1).</p>
 <h2>AUTHOR</h2>
<p><b>lftpget</b> is Copyright (c) 1999-2000 Alexander V. Lukyanov &lt;lav@yars.free.net&gt;.</p>
<p>This manual page was initially written by Francois Wendling &lt;frwendling@free.fr&gt; and later updated by Alexander V. Lukyanov.</p>
