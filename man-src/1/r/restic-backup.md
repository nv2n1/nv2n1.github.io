---
title: "restic-backup(1)"
name: "restic-backup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-backup/"
description: "restic-backup – Create a new backup of files and/or directories"
---

<p>restic-backup – Create a new backup of files and/or directories</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic backup [flags] [FILE/DIR] ...</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;backup&quot; command creates a new snapshot and saves the files and directories given as the arguments.</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was a fatal error (no snapshot created). Exit status is 3 if some source data could not be read (incomplete snapshot created). Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>-n</b>, <b>--dry-run</b>[=false] 	do not upload or write any data, just show what would be done</p>

<p><b>-e</b>, <b>--exclude</b>=[] 	exclude a <b>pattern</b> (can be specified multiple times)</p>

<p><b>--exclude-caches</b>[=false] 	excludes cache directories that are marked with a CACHEDIR.TAG file. See https://bford.info/cachedir/ for the Cache Directory Tagging Standard</p>

<p><b>--exclude-file</b>=[] 	read exclude patterns from a <b>file</b> (can be specified multiple times)</p>

<p><b>--exclude-if-present</b>=[] 	takes <b>filename[:header]</b>, exclude contents of directories containing filename (except filename itself) if header of that file is as provided (can be specified multiple times)</p>

<p><b>--exclude-larger-than</b>=&quot;&quot; 	max <b>size</b> of the files to be backed up (allowed suffixes: k/K, m/M, g/G, t/T)</p>

<p><b>--files-from</b>=[] 	read the files to backup from <b>file</b> (can be combined with file args; can be specified multiple times)</p>

<p><b>--files-from-raw</b>=[] 	read the files to backup from <b>file</b> (can be combined with file args; can be specified multiple times)</p>

<p><b>--files-from-verbatim</b>=[] 	read the files to backup from <b>file</b> (can be combined with file args; can be specified multiple times)</p>

<p><b>-f</b>, <b>--force</b>[=false] 	force re-reading the source files/directories (overrides the &quot;parent&quot; flag)</p>

<p><b>-g</b>, <b>--group-by</b>=host,paths 	<b>group</b> snapshots by host, paths and/or tags, separated by comma (disable grouping with '')</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for backup</p>

<p><b>-H</b>, <b>--host</b>=&quot;&quot; 	set the <b>hostname</b> for the snapshot manually (default: $RESTIC_HOST). To prevent an expensive rescan use the &quot;parent&quot; flag</p>

<p><b>--iexclude</b>=[] 	same as --exclude <b>pattern</b> but ignores the casing of filenames</p>

<p><b>--iexclude-file</b>=[] 	same as --exclude-file but ignores casing of <b>file</b>names in patterns</p>

<p><b>--ignore-ctime</b>[=false] 	ignore ctime changes when checking for modified files</p>

<p><b>--ignore-inode</b>[=false] 	ignore inode number and ctime changes when checking for modified files</p>

<p><b>--no-scan</b>[=false] 	do not run scanner to estimate size of backup</p>

<p><b>-x</b>, <b>--one-file-system</b>[=false] 	exclude other file systems, don't cross filesystem boundaries and subvolumes</p>

<p><b>--parent</b>=&quot;&quot; 	use this parent <b>snapshot</b> (default: latest snapshot in the group determined by --group-by and not newer than the timestamp determined by --time)</p>

<p><b>--read-concurrency</b>=0 	read <b>n</b> files concurrently (default: $RESTIC_READ_CONCURRENCY or 2)</p>

<p><b>--skip-if-unchanged</b>[=false] 	skip snapshot creation if identical to parent snapshot</p>

<p><b>--stdin</b>[=false] 	read backup from stdin</p>

<p><b>--stdin-filename</b>=&quot;stdin&quot; 	<b>filename</b> to use when reading from stdin</p>

<p><b>--stdin-from-command</b>[=false] 	interpret arguments as command to execute and store its stdout</p>

<p><b>--tag</b>=[] 	add <b>tags</b> for the new snapshot in the format <b>tag[,tag,...]</b> (can be specified multiple times)</p>

<p><b>--time</b>=&quot;&quot; 	<b>time</b> of the backup (ex. '2012-11-01 22:08:41') (default: now)</p>

<p><b>--with-atime</b>[=false] 	store the atime for all files and directories</p>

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
