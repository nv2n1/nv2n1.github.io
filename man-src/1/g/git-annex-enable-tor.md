---
title: "git-annex-enable-tor(1)"
name: "git-annex-enable-tor"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-enable-tor/"
description: "git-annex-enable-tor – enable tor hidden service"
---

<p>git-annex-enable-tor – enable tor hidden service</p> <h2>SYNOPSIS</h2>
<p>git annex enable-tor</p><pre><code>sudo git annex enable-tor $(id -u)</code></pre><h2>DESCRIPTION</h2>
<p>This command enables a tor hidden service for git-annex.</p>
<p>It modifies <b>/etc/tor/torrc</b> to register the hidden service. If run as a normal user, it will try to use sudo/su/etc to get root access to modify that file. If you run it as root, pass it your non-root user id number, as output by <b>id -u</b></p>
<p>After this command is run, <b>git annex remotedaemon</b> can be run to serve the tor hidden service, and then <b>git-annex p2p --pair</b> or <b>git-annex p2p --gen-addresses</b> can be run to give other users access to your repository via the tor hidden service.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-p2p(1)</p>
<p>git-annex-remotedaemon(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
