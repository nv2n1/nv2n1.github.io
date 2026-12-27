---
title: "restic(1)"
name: "restic"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic/"
description: "restic – Backup and restore files"
---

<p>restic – Backup and restore files</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic [flags]</code></pre><h2>DESCRIPTION</h2>
<p>restic is a backup program which allows saving multiple revisions of files and directories in an encrypted repository stored on different backends.</p>

<p>The full documentation can be found at https://restic.readthedocs.io/ .</p>

 <h2>OPTIONS</h2>
<p><b>--cacert</b>=[] 	<b>file</b> to load root certificates from (default: use system certificates or $RESTIC_CACERT)</p>

<p><b>--cache-dir</b>=&quot;&quot; 	set the cache <b>directory</b>. (default: use system default cache directory)</p>

<p><b>--cleanup-cache</b>[=false] 	auto remove old cache directories</p>

<p><b>--compression</b>=auto 	compression mode (only available for repository format version 2), one of (auto|off|fastest|better|max) (default: $RESTIC_COMPRESSION)</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for restic</p>

<p><b>--http-user-agent</b>=&quot;&quot; 	set a http user agent for outgoing http requests</p>

<p><b>--insecure-no-password</b>[=false] 	use an empty password for the repository, must be passed to every restic command (insecure)</p>

<p><b>--insecure-tls</b>[=false] 	skip TLS certificate verification when connecting to the repository (insecure)</p>

<p><b>--json</b>[=false] 	set output mode to JSON for commands that support it</p>

<p><b>--key-hint</b>=&quot;&quot; 	<b>key</b> ID of key to try decrypting first (default: $RESTIC_KEY_HINT)</p>

<p><b>--limit-download</b>=0 	limits downloads to a maximum <b>rate</b> in KiB/s. (default: unlimited)</p>

<p><b>--limit-upload</b>=0 	limits uploads to a maximum <b>rate</b> in KiB/s. (default: unlimited)</p>

<p><b>--no-cache</b>[=false] 	do not use a local cache</p>

<p><b>--no-extra-verify</b>[=false] 	skip additional verification of data before upload (see documentation)</p>

<p><b>--no-lock</b>[=false] 	do not lock the repository, this allows some operations on read-only repositories</p>

<p><b>-o</b>, <b>--option</b>=[] 	set extended option (<b>key=value</b>, can be specified multiple times)</p>

<p><b>--pack-size</b>=0 	set target pack <b>size</b> in MiB, created pack files may be larger (default: $RESTIC_PACK_SIZE)</p>

<p><b>--password-command</b>=&quot;&quot; 	shell <b>command</b> to obtain the repository password from (default: $RESTIC_PASSWORD_COMMAND)</p>

<p><b>-p</b>, <b>--password-file</b>=&quot;&quot; 	<b>file</b> to read the repository password from (default: $RESTIC_PASSWORD_FILE)</p>

<p><b>-q</b>, <b>--quiet</b>[=false] 	do not output comprehensive progress report</p>

<p><b>-r</b>, <b>--repo</b>=&quot;&quot; 	<b>repository</b> to backup to or restore from (default: $RESTIC_REPOSITORY)</p>

<p><b>--repository-file</b>=&quot;&quot; 	<b>file</b> to read the repository location from (default: $RESTIC_REPOSITORY_FILE)</p>

<p><b>--retry-lock</b>=0s 	retry to lock the repository if it is already locked, takes a value like 5m or 2h (default: no retries)</p>

<p><b>--stuck-request-timeout</b>=5m0s 	<b>duration</b> after which to retry stuck requests</p>

<p><b>--tls-client-cert</b>=&quot;&quot; 	path to a <b>file</b> containing PEM encoded TLS client certificate and private key (default: $RESTIC_TLS_CLIENT_CERT)</p>

<p><b>-v</b>, <b>--verbose</b>[=0] 	be verbose (specify multiple times or a level using --verbose=n``, max level/times is 2)</p>

 <h2>SEE ALSO</h2>
<p><b>restic-backup(1)</b>, <b>restic-cache(1)</b>, <b>restic-cat(1)</b>, <b>restic-check(1)</b>, <b>restic-copy(1)</b>, <b>restic-diff(1)</b>, <b>restic-dump(1)</b>, <b>restic-features(1)</b>, <b>restic-find(1)</b>, <b>restic-forget(1)</b>, <b>restic-generate(1)</b>, <b>restic-init(1)</b>, <b>restic-key(1)</b>, <b>restic-list(1)</b>, <b>restic-ls(1)</b>, <b>restic-migrate(1)</b>, <b>restic-mount(1)</b>, <b>restic-options(1)</b>, <b>restic-prune(1)</b>, <b>restic-recover(1)</b>, <b>restic-repair(1)</b>, <b>restic-restore(1)</b>, <b>restic-rewrite(1)</b>, <b>restic-snapshots(1)</b>, <b>restic-stats(1)</b>, <b>restic-tag(1)</b>, <b>restic-unlock(1)</b>, <b>restic-version(1)</b></p>
