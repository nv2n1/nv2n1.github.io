---
title: "restic-rewrite(1)"
name: "restic-rewrite"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-rewrite/"
description: "restic-rewrite – Rewrite snapshots to exclude files or change metadata"
---

<p>restic-rewrite – Rewrite snapshots to exclude files or change metadata</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic rewrite [flags] [snapshotID ...]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;rewrite&quot; command creates new snapshots from existing ones. You can use exclude or include filters to control which files are included in the new snapshots. Unless --new-host or --new-time is specified, metadata (time, host, tags) is preserved.</p>

<p>The snapshots to rewrite are specified using the --host, --tag and --path options, or by providing a list of snapshot IDs. Please note that specifying neither any of these options nor a snapshot ID will cause the command to rewrite all snapshots.</p>

<p>The special tag 'rewrite' will be added to the new snapshots to distinguish them from the original ones, unless --forget is used. If the --forget option is used, the original snapshots will instead be directly removed from the repository.</p>

<p>Please note that the --forget option only removes the snapshots and not the actual data stored in the repository. In order to delete the no longer referenced data, use the &quot;prune&quot; command.</p>

<p>When rewrite is used with the --snapshot-summary option, a new snapshot is created containing statistics summary data. Only two fields in the summary will be non-zero: TotalFilesProcessed and TotalBytesProcessed.</p>

<p>When rewrite is called with one of the --exclude or --include options, TotalFilesProcessed and TotalBytesProcessed will be updated in the snapshot summary.</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was any error. Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--dry-run</b>[=false] 	do not do anything, just print what would be done</p>

<p><b>-e</b>, <b>--exclude</b>=[] 	exclude a <b>pattern</b> (can be specified multiple times)</p>

<p><b>--exclude-file</b>=[] 	read exclude patterns from a <b>file</b> (can be specified multiple times)</p>

<p><b>--forget</b>[=false] 	remove original snapshots after creating new ones</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for rewrite</p>

<p><b>-H</b>, <b>--host</b>=[] 	only consider snapshots for this <b>host</b> (can be specified multiple times, use empty string to unset default value) (default: $RESTIC_HOST)</p>

<p><b>--iexclude</b>=[] 	same as --exclude <b>pattern</b> but ignores the casing of filenames</p>

<p><b>--iexclude-file</b>=[] 	same as --exclude-file but ignores casing of <b>file</b>names in patterns</p>

<p><b>--iinclude</b>=[] 	same as --include <b>pattern</b> but ignores the casing of filenames</p>

<p><b>--iinclude-file</b>=[] 	same as --include-file but ignores casing of <b>file</b>names in patterns</p>

<p><b>-i</b>, <b>--include</b>=[] 	include a <b>pattern</b> (can be specified multiple times)</p>

<p><b>--include-file</b>=[] 	read include patterns from a <b>file</b> (can be specified multiple times)</p>

<p><b>--new-host</b>=&quot;&quot; 	replace hostname</p>

<p><b>--new-time</b>=&quot;&quot; 	replace time of the backup</p>

<p><b>--path</b>=[] 	only consider snapshots including this (absolute) <b>path</b> (can be specified multiple times, snapshots must include all specified paths)</p>

<p><b>-s</b>, <b>--snapshot-summary</b>[=false] 	create snapshot summary record if it does not exist</p>

<p><b>--tag</b>=[] 	only consider snapshots including <b>tag[,tag,...]</b> (can be specified multiple times)</p>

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
