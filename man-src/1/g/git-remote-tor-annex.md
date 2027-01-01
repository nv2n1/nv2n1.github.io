---
title: "git-remote-tor-annex(1)"
name: "git-remote-tor-annex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-remote-tor-annex/"
description: "git-remote-tor-annex – remote helper program to talk to git-annex over tor"
---

<p>git-remote-tor-annex – remote helper program to talk to git-annex over tor</p> <h2>SYNOPSIS</h2>
<p>git fetch tor-annex::address.onion:port</p><p>git remote add tor tor-annex::address.onion:port</p><h2>DESCRIPTION</h2>
<p>This is a git remote helper program that allows git to pull and push over <a href="/docs/linux/man/1-tor/">tor</a>(1), communicating with a tor hidden service.</p>
<p>The tor hidden service probably requires an authtoken to use it. The authtoken can be provided in the environment variable <b>GIT_ANNEX_P2P_AUTHTOKEN</b>. Or, if there is a file in <b>.git/annex/creds/</b> matching the onion address of the hidden service, its first line is used as the authtoken.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gitremote-helpers/">gitremote-helpers</a>(1)</p>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-enable-tor(1)</p>
<p>git-annex-remotedaemon(1)</p>
<p>git-remote-p2p-annex(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
