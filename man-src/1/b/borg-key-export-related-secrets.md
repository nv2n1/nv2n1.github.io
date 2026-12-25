---
title: "borg-key-export-related-secrets(1)"
name: "borg-key-export-related-secrets"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-key-export-related-secrets/"
description: "borg-key-export-related-secrets – Export secrets for creating related repositories"
---

<p>borg-key-export-related-secrets - Export secrets for creating related repositories</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] key export-related-secrets [options]
    [REPOSITORY] [PATH]</code></pre><h2>DESCRIPTION</h2>
<p>This command exports the deduplication secrets (<b>id_key</b> and <b>chunk_seed</b>) of a repository. These secrets can be used to initialize a <b>related repository</b>.</p>
<p>Related repositories share the same deduplication metadata but have their own independent encryption keys. This is useful for:</p> <dl> 
<dt>1.</dt> 
<dd>Creating independent backup targets that still benefit from being &quot;compatible&quot; for future archive transfers.</dd> 
<dt>2.</dt> 
<dd>Preparing for a migration to Borg 2.0, where archives can be transferred between related repositories using <b>borg transfer</b>.</dd>
</dl><p>The exported secrets are stored in a JSON file. This file contains sensitive information and should be deleted immediately after usage.</p>
<p>Examples:</p> 
<pre># Export secrets from an existing repository
$ borg key export-related-secrets /path/to/repo1 secrets.json
# Initialize a new related repository using these secrets
$ borg init --import-related-secrets=secrets.json --encryption=repokey /path/to/repo2
$ rm secrets.json
</pre>
<p><b>Important:</b></p> <p>When initializing a related repository using <b>borg init --import-related-secrets</b>, the new repository must use the same ID hash algorithm (either both HMAC-SHA256 or both BLAKE2) as the original repository.</p>
<ul> <li>HMAC-SHA256: <b>repokey</b>, <b>keyfile</b>, <b>authenticated</b></li> <li>BLAKE2: <b>repokey-blake2</b>, <b>keyfile-blake2</b>, <b>authenticated-blake2</b></li>
</ul>
<p><b>Warning:</b></p> <p>Please note that future Borg 2.0 versions might remove support for BLAKE2 in new repositories (see #8867).</p><h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3>
<p>REPOSITORY</p> <dl> 
<dt><b>PATH</b></dt> 
<dd>where to store the secrets</dd>
</dl><h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
