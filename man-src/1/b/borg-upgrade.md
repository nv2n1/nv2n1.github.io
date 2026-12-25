---
title: "borg-upgrade(1)"
name: "borg-upgrade"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-upgrade/"
description: "borg-upgrade – upgrade a repository from a previous version"
---

<p>borg-upgrade - upgrade a repository from a previous version</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] upgrade [options] [REPOSITORY]</code></pre><h2>DESCRIPTION</h2>
<p>Upgrade an existing, local Borg repository.</p> <h3>When you do not need borg upgrade</h3>
<p>Not every change requires that you run <b>borg upgrade</b>.</p>
<p>You do <b>not</b> need to run it when:</p> <ul> <li>moving your repository to a different place</li> <li>upgrading to another point release (like 1.0.x to 1.0.y), except when noted otherwise in the changelog</li> <li>upgrading from 1.0.x to 1.1.x, except when noted otherwise in the changelog</li>
</ul><h3>Borg 1.x.y upgrades</h3>
<p>Archive TAM authentication:</p>
<p>Use <b>borg upgrade --archives-tam REPO</b> to add archive TAMs to all archives that are not TAM authenticated yet. This is a convenient method to just trust all archives present - if an archive does not have TAM authentication yet, a TAM will be added. Archives created by old borg versions &lt; 1.0.9 do not have TAMs. Archives created by newer borg versions should have TAMs already. If you have a high-risk environment, you should not just run this, but first verify that the archives are authentic and not malicious (== have good content, have a good timestamp). Borg 1.2.5+ needs all archives to be TAM authenticated for safety reasons.</p>
<p>This upgrade needs to be done once per repository.</p>
<p>Manifest TAM authentication:</p>
<p>Use <b>borg upgrade --tam REPO</b> to require manifest authentication introduced with Borg 1.0.9 to address security issues. This means that modifying the repository after doing this with a version prior to 1.0.9 will raise a validation error, so only perform this upgrade after updating all clients using the repository to 1.0.9 or newer.</p>
<p>This upgrade should be done on each client for safety reasons.</p>
<p>If a repository is accidentally modified with a pre-1.0.9 client after this upgrade, use <b>borg upgrade --tam --force REPO</b> to remedy it.</p>
<p>If you routinely do this you might not want to enable this upgrade (which will leave you exposed to the security issue). You can reverse the upgrade by issuing <b>borg upgrade --disable-tam REPO</b>.</p>
<p>See &lt;https://borgbackup.readthedocs.io/en/stable/changes.html#pre-1-0-9-manifest-spoofing-vulnerability&gt; for details.</p> <h3>Attic and Borg 0.xx to Borg 1.x</h3>
<p>This currently supports converting an Attic repository to Borg and also helps with converting Borg 0.xx to 1.0.</p>
<p>Currently, only LOCAL repositories can be upgraded (issue #465).</p>
<p>Please note that <b>borg create</b> (since 1.0.0) uses bigger chunks by default than old borg or attic did, so the new chunks won't deduplicate with the old chunks in the upgraded repository. See <b>--chunker-params</b> option of <b>borg create</b> and <b>borg recreate</b>.</p>
<p><b>borg upgrade</b> will change the magic strings in the repository's segments to match the new Borg magic strings. The key files found in $ATTIC_KEYS_DIR or ~/.attic/keys/ will also be converted and copied to $BORG_KEYS_DIR or ~/.config/borg/keys.</p>
<p>The cache files are converted, from $ATTIC_CACHE_DIR or ~/.cache/attic to $BORG_CACHE_DIR or ~/.cache/borg, but the cache layout between Borg and Attic changed, so it is possible the first backup after the conversion takes longer than expected due to the cache re-sync.</p>
<p>Upgrade should be able to resume if interrupted, although it will still iterate over all segments. If you want to start from scratch, use <b>borg delete</b> over the copied repository to make sure the cache files are also removed:</p> 
<pre>borg delete borg
</pre>
<p>Unless <b>--inplace</b> is specified, the upgrade process first creates a backup copy of the repository, in REPOSITORY.before-upgrade-DATETIME, using hardlinks. This requires that the repository and its parent directory reside on same filesystem so the hardlink copy can work. This takes longer than in place upgrades, but is much safer and gives progress information (as opposed to <b>cp -al</b>). Once you are satisfied with the conversion, you can safely destroy the backup copy.</p>
<p>WARNING: Running the upgrade in place will make the current copy unusable with older version, with no way of going back to previous versions. This can PERMANENTLY DAMAGE YOUR REPOSITORY! Attic CAN NOT READ BORG REPOSITORIES, as the magic strings have changed. You have been warned.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>path to the repository to be upgraded</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-n<i>,</i><b> --dry-run</b></b></dt> 
<dd>do not change repository</dd> 
<dt><b>--inplace</b></dt> 
<dd>rewrite repository in place, with no chance of going back to older versions of the repository.</dd> 
<dt><b>--force</b></dt> 
<dd>Force upgrade</dd> 
<dt><b>--tam</b></dt> 
<dd>Enable manifest authentication (in key and cache) (Borg 1.0.9 and later).</dd> 
<dt><b>--check-tam</b></dt> 
<dd>check manifest authentication (in key and cache).</dd> 
<dt><b>--disable-tam</b></dt> 
<dd>Disable manifest authentication (in key and cache).</dd> 
<dt><b>--check-archives-tam</b></dt> 
<dd>check TAM authentication for all archives.</dd> 
<dt><b>--archives-tam</b></dt> 
<dd>add TAM authentication for all archives.</dd>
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
<h3>Upgrading a passphrase-encrypted Attic repo</h3>
<p>Attic offered a &quot;passphrase&quot; encryption mode, but this was removed in Borg 1.0 and replaced by the &quot;repokey&quot; mode (which stores the passphrase-protected encryption key in the repository config).</p>
<p>Thus, to upgrade a &quot;passphrase&quot; Attic repo to a &quot;repokey&quot; Borg repo, two steps are needed, in this order:</p> <ul> <li>borg upgrade repo</li> <li>borg key migrate-to-repokey repo</li>
</ul><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
