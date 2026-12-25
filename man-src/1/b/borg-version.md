---
title: "borg-version(1)"
name: "borg-version"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-version/"
description: "borg-version – Display the borg client / borg server version"
---

<p>borg-version - Display the borg client / borg server version</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] version [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays the Borg client version / Borg server version.</p>
<p>If a local repository is given, the client code directly accesses the repository, thus we show the client version also as the server version.</p>
<p>If a remote repository is given (e.g., ssh:), the remote Borg is queried and its version is displayed as the server version.</p>
<p>Examples:</p> 
<pre># local repo (client uses 1.4.0 alpha version)
$ borg version /mnt/backup
1.4.0a / 1.4.0a
# remote repo (client uses 1.4.0 alpha, server uses 1.2.7 release)
$ borg version ssh://borg@borgbackup:repo
1.4.0a / 1.2.7
</pre>
<p>Due to the version tuple format used in Borg client/server negotiation, only a simplified version is displayed (as provided by <b>borg.version.format_version</b>).</p>
<p>There is also <b>borg --version</b> to display a potentially more precise client version.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository (used to determine client/server situation)</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
