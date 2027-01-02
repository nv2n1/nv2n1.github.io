---
title: "borg2-upgrade(1)"
name: "borg2-upgrade"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg2-upgrade/"
description: "borg-upgrade – upgrade a repository from a previous version"
---

<p>borg-upgrade – upgrade a repository from a previous version</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] upgrade [options]</code></pre><h2>DESCRIPTION</h2>
<p>Upgrade an existing, local Borg repository.</p> <h3>When you do not need borg upgrade</h3>
<p>Not every change requires that you run <b>borg upgrade</b>.</p>
<p>You do <b>not</b> need to run it when:</p> <ul> <li>moving your repository to a different place</li> <li>upgrading to another point release (like 1.0.x to 1.0.y), except when noted otherwise in the changelog</li> <li>upgrading from 1.0.x to 1.1.x, except when noted otherwise in the changelog</li>
</ul><h3>Borg 1.x.y upgrades</h3>
<p>Use <b>borg upgrade --tam REPO</b> to require manifest authentication introduced with Borg 1.0.9 to address security issues. This means that modifying the repository after doing this with a version prior to 1.0.9 will raise a validation error, so perform this upgrade only after updating all clients using the repository to 1.0.9 or newer.</p>
<p>This upgrade should be done on each client for safety reasons.</p>
<p>If a repository is accidentally modified with a pre-1.0.9 client after this upgrade, use <b>borg upgrade --tam --force REPO</b> to remedy it.</p>
<p>If you routinely do this you might not want to enable this upgrade (which will leave you exposed to the security issue). You can reverse the upgrade by issuing <b>borg upgrade --disable-tam REPO</b>.</p>
<p>See <i>https://borgbackup.readthedocs.io/en/stable/changes.html#pre-1-0-9-manifest-spoofing-vulnerability</i> for details.</p> <h3>Borg 0.xx to Borg 1.x</h3>
<p>This currently supports converting Borg 0.xx to 1.0.</p>
<p>Currently, only LOCAL repositories can be upgraded (issue #465).</p>
<p>Please note that <b>borg create</b> (since 1.0.0) uses bigger chunks by default than old borg did, so the new chunks won't deduplicate with the old chunks in the upgraded repository. See <b>--chunker-params</b> option of <b>borg create</b> and <b>borg recreate</b>.</p> <h2>OPTIONS</h2>
<p>See <i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i> for common options of Borg commands.</p> <h3>optional arguments</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change repository</dd> 
<dt><b>--inplace</b></dt> 
<dd>rewrite repository in place, with no chance of going back to older versions of the repository.</dd> 
<dt><b>--force</b></dt> 
<dd>Force upgrade</dd> 
<dt><b>--tam</b></dt> 
<dd>Enable manifest authentication (in key and cache) (Borg 1.0.9 and later).</dd> 
<dt><b>--disable-tam</b></dt> 
<dd>Disable manifest authentication (in key and cache).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Upgrade the borg repository to the most recent version.
$ borg upgrade -v /path/to/repo
making a hardlink copy in /path/to/repo.before-upgrade-2016-02-15-20:51:55
opening attic repository with borg and converting
no key file found for repository
converting repo index /path/to/repo/index.0
converting 1 segments...
converting borg 0.xx to borg current
no key file found for repository
</pre>
<h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-borg-common/">borg-common</a>(1)</i></p> <h2>AUTHOR</h2>
<p>The Borg Collective</p>
