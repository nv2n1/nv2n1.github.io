---
title: "git-update-server-info(1)"
name: "git-update-server-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-update-server-info/"
description: "git-update-server-info – Update auxiliary info file to help dumb servers"
---

<p>git-update-server-info – Update auxiliary info file to help dumb servers</p> <h2>SYNOPSIS</h2>
<pre><code>git update-server-info [-f | --force]</code></pre><h2>DESCRIPTION</h2>
<p>A dumb server that does not do on-the-fly pack generations must have some auxiliary information files in $GIT_DIR/info and $GIT_OBJECT_DIRECTORY/info directories to help clients discover what references and packs the server has. This command generates such auxiliary files.</p> <h2>OPTIONS</h2>
<p>-f, --force</p>
<p>Update the info files from scratch.</p> <h2>OUTPUT</h2>
<p>Currently the command updates the following files. Please see <b><a href="/docs/linux/man/5-gitrepository-layout/">gitrepository-layout</a></b>(5) for a description of what they are for:</p>

<p>•objects/info/packs</p>

<p>•info/refs</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
