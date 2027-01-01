---
title: "git-annex-webapp(1)"
name: "git-annex-webapp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-webapp/"
description: "git-annex-webapp – launch webapp"
---

<p>git-annex-webapp – launch webapp</p> <h2>SYNOPSIS</h2>
<pre><code>git annex webapp</code></pre><h2>DESCRIPTION</h2>
<p>Opens a web app, that allows easy setup of a git-annex repository, and control of the git-annex assistant. If the assistant is not already running, it will be started. This will cause new files to be added and syncing operations to be performed.</p>
<p>By default, the webapp can only be accessed from localhost, and running it opens a browser window.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--listen=address</b></dt> 
 
 
<dd>Useful for using the webapp on a remote computer. This makes the webapp listen on the specified IP address. (Or on the address that a specified hostname resolves to.)</dd> 
 
<dd>This disables running a local web browser, and outputs the url you can use to open the webapp.</dd> 
 
<dd>Set annex.listen in the git config to make the webapp always listen on an IP address.</dd> 
<dt><b>--port=number</b></dt> 
<dd>Use this option to specify a port for the webapp. By default, the webapp picks an unused port.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>USING HTTPS</h2>
<p>When using the webapp on a remote computer, you'll almost certainly want to enable HTTPS. The webapp will use HTTPS if it finds a .git/annex/privkey.pem and .git/annex/certificate.pem. Here's one way to generate those files, using a self-signed certificate:</p>
<p> <br/> openssl genrsa -out .git/annex/privkey.pem 4096 <br/> openssl req -new -x509 -key .git/annex/privkey.pem &gt; .git/annex/certificate.pem</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-assistant(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
