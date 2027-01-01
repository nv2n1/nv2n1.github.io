---
title: "git-annex-remotedaemon(1)"
name: "git-annex-remotedaemon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-remotedaemon/"
description: "git-annex-remotedaemon – persistent communication with remotes"
---

<p>git-annex-remotedaemon – persistent communication with remotes</p> <h2>SYNOPSIS</h2>
<pre><code>git annex remotedaemon</code></pre><h2>DESCRIPTION</h2>
<p>The remotedaemon provides persistent communication with remotes.</p>
<p>Several types of remotes are supported:</p>
<p>For ssh remotes, the remotedaemon tries to maintain a connection to the remote git repository, and uses git-annex-shell notifychanges to detect when the remote git repository has changed, and fetches changes from it. For this to work, the git remote must have <a href="/docs/linux/man/1-git-annex-shell/">git-annex-shell</a>(1) installed, with notifychanges support. The first version of git-annex-shell that supports it is 5.20140405.</p>
<p>For tor-annex remotes, the remotedaemon runs a tor hidden service, accepting connections from other nodes and serving up the contents of the repository. This is only done if you first run <b>git annex enable-tor</b>. Use <b>git annex p2p</b> to configure access to tor-annex remotes.</p>
<p>For p2p-annex remotes, the remotedaemon runs a command <b>git-annex-p2p-&lt;netname&gt;</b> to get a socket file, listens to the socket file for connections from other peers, and serves up the contents of the repository. This is only done if you first run <b>git-annex p2p --enable &lt;netname&gt;</b>.</p>
<p>Note that when <b>remote.&lt;name&gt;.annex-pull</b> is set to false, the remotedaemon will avoid fetching changes from that remote.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--foreground</b></dt> 
 
 
<dd>Don't fork to the background, and communicate on stdin/stdout using a simple textual protocol. The assistant runs the remotedaemon this way.</dd> 
 
<dd>Commands in the protocol include LOSTNET, which tells the remotedaemon that the network connection has been lost, and causes it to stop any TCP connctions. That can be followed by RESUME when the network connection comes back up.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-assistant(1)</p>
<p>git-annex-enable-tor(1)</p>
<p>git-annex-p2p(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
