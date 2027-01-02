---
title: "git-branchmove(1)"
name: "git-branchmove"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-branchmove/"
description: "git-branchmove – move branches to or from a remote"
---

<p>git-branchmove – move branches to or from a remote</p> <h2>SYNOPSIS</h2>
<pre><code>git-branchmove [--detach|-d] get|put remote pattern...</code></pre><h2>DESCRIPTION</h2>
<p>Move branches matching <i>pattern</i> to or from git remote <i>remote</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--detach</b>|<b>-d</b></dt> 
<dd>If the move would delete the currently checked out branch in the source repository, attempt to detach HEAD first. <p>Note that in the case of the <b>get</b> operation, the attempt to detach HEAD is somewhat fragile. You will need unrestricted SSH access to the remote, and pushInsteadOf git configuration keys will not always be expanded, due to limitations in git.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>This Perl version of <b>git-branchmove</b> was written by Sean Whitton &lt;spwhitton@spwhitton.name&gt;, based on an earlier shell script by Ian Jackson. That script made some assumptions that we try to avoid, for compatibility with more git remotes and local git configurations.</p>
