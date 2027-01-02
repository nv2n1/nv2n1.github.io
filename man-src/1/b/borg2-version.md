---
title: "borg2-version(1)"
name: "borg2-version"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-version/"
description: "borg-version – Displays the Borg client and server versions."
---

<p>borg-version - Displays the Borg client and server versions.</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] version [options]</code></pre><h2>DESCRIPTION</h2>
<p>This command displays the Borg client and server versions.</p>
<p>For current repositories the client code directly accesses the repository (also for &lt;ssh://&gt; repositories), so the client version is shown as the server version, too.</p>
<p>If a legacy (borg 1.x / v1) repository is given via &lt;ssh://&gt; together with --from-borg1, the remote Borg is queried, and its version is displayed as the server version.</p>
<p>Examples:</p> 
<pre># local repository
$ borg -r /mnt/backup version
2.0.0 / 2.0.0
# legacy remote repository (client uses 2.0.0, server uses 1.4.5 release)
$ borg -r ssh://borg@borgbackup/repo version --from-borg1
2.0.0 / 1.4.5
</pre>
<p>Due to the version tuple format used in Borg client/server negotiation, only a simplified version is displayed (as provided by borg.version.format_version).</p>
<p>You can also use <b>borg --version</b> to display a potentially more precise client version.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>options</h3> <dl> 
<dt><b>--json</b></dt> 
<dd>format output as JSON</dd> 
<dt><b>--from-borg1</b></dt> 
<dd>repository is Borg 1.x</dd>
</dl><h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
