---
title: "restic-restore(1)"
name: "restic-restore"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-restore/"
description: "restic-restore – Extract the data from a snapshot"
---

<p>restic-restore – Extract the data from a snapshot</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic restore [flags] snapshotID</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;restore&quot; command extracts the data from a snapshot from the repository to a directory.</p>

<p>The special snapshotID &quot;latest&quot; can be used to restore the latest snapshot in the repository.</p>

<p>To only restore a specific subfolder, you can use the &quot;snapshotID:subfolder&quot; syntax, where &quot;subfolder&quot; is a path within the snapshot tree as shown by &quot;restic ls&quot;.</p>

<p>POSIX ACLs are always restored by their numeric value, while file ownership can optionally be restored by name instead of numeric value.</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was any error. Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>--delete</b>[=false] 	delete files from target directory if they do not exist in snapshot. Use '--dry-run -vv' to check what would be deleted</p>

<p><b>--dry-run</b>[=false] 	do not write any data, just show what would be done</p>

<p><b>-e</b>, <b>--exclude</b>=[] 	exclude a <b>pattern</b> (can be specified multiple times)</p>

<p><b>--exclude-file</b>=[] 	read exclude patterns from a <b>file</b> (can be specified multiple times)</p>

<p><b>--exclude-xattr</b>=[] 	exclude xattr by <b>pattern</b> (can be specified multiple times)</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for restore</p>

<p><b>-H</b>, <b>--host</b>=[] 	only consider snapshots for this <b>host</b>, when snapshot ID &quot;latest&quot; is given (can be specified multiple times, use empty string to unset default value) (default: $RESTIC_HOST)</p>

<p><b>--iexclude</b>=[] 	same as --exclude <b>pattern</b> but ignores the casing of filenames</p>

<p><b>--iexclude-file</b>=[] 	same as --exclude-file but ignores casing of <b>file</b>names in patterns</p>

<p><b>--iinclude</b>=[] 	same as --include <b>pattern</b> but ignores the casing of filenames</p>

<p><b>--iinclude-file</b>=[] 	same as --include-file but ignores casing of <b>file</b>names in patterns</p>

<p><b>-i</b>, <b>--include</b>=[] 	include a <b>pattern</b> (can be specified multiple times)</p>

<p><b>--include-file</b>=[] 	read include patterns from a <b>file</b> (can be specified multiple times)</p>

<p><b>--include-xattr</b>=[] 	include xattr by <b>pattern</b> (can be specified multiple times)</p>

<p><b>--overwrite</b>=always 	overwrite behavior, one of (always|if-changed|if-newer|never)</p>

<p><b>--ownership-by-name</b>[=false] 	restore file ownership by user name and group name (except POSIX ACLs)</p>

<p><b>--path</b>=[] 	only consider snapshots including this (absolute) <b>path</b>, when snapshot ID &quot;latest&quot; is given (can be specified multiple times, snapshots must include all specified paths)</p>

<p><b>--sparse</b>[=false] 	restore files as sparse</p>

<p><b>--tag</b>=[] 	only consider snapshots including <b>tag[,tag,...]</b>, when snapshot ID &quot;latest&quot; is given (can be specified multiple times)</p>

<p><b>-t</b>, <b>--target</b>=&quot;&quot; 	directory to extract data to</p>

<p><b>--verify</b>[=false] 	verify restored files content</p>

 <h2>OPTIONS INHERITED FROM PARENT COMMANDS</h2>
<p><b>--cacert</b>=[] 	<b>file</b> to load root certificates from (default: use system certificates or $RESTIC_CACERT)</p>

<p><b>--cache-dir</b>=&quot;&quot; 	set the cache <b>directory</b>. (default: use system default cache directory)</p>

<p><b>--cleanup-cache</b>[=false] 	auto remove old cache directories</p>

<p><b>--compression</b>=auto 	compression mode (only available for repository format version 2), one of (auto|off|fastest|better|max) (default: $RESTIC_COMPRESSION)</p>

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
<p><b>restic(1)</b></p>
