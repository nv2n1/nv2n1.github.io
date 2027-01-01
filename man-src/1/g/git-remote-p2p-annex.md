---
title: "git-remote-p2p-annex(1)"
name: "git-remote-p2p-annex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-p2p-annex/"
description: "git-remote-p2p-annex – remote helper program to talk to git-annex over a P2P network"
---

<p>git-remote-p2p-annex – remote helper program to talk to git-annex over a P2P network</p> <h2>SYNOPSIS</h2>
<p>git fetch p2p-annex::netname+address</p><p>git remote add foo p2p-annex::netname+address</p><h2>DESCRIPTION</h2>
<p>This is a git remote helper program that allows git to pull and push over a P2P network.</p>
<p>This uses a command <b>git-annex-p2p-&lt;netname&gt;</b> to communicate with the P2P network.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gitremote-helpers/">gitremote-helpers</a>(1)</p>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-p2p(1)</p>
<p>git-annex-remotedaemon(1)</p>
<p>git-remote-tor-annex(1)</p>
<p>&lt;https://git-annex.branchable.com/design/generic_p2p_transport/&gt;</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
