---
title: "restic-forget(1)"
name: "restic-forget"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-forget/"
description: "restic-forget – Remove snapshots from the repository"
---

<p>restic-forget – Remove snapshots from the repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic forget [flags] [snapshot ID] [...]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;forget&quot; command removes snapshots according to a policy. All snapshots are first divided into groups according to &quot;--group-by&quot;, and after that the policy specified by the &quot;--keep-<i>&quot; options is applied to each group individually.</i> <i>If there are not enough snapshots to keep one for each duration related</i> <i>&quot;--keep-{within-,}</i>&quot; option, the oldest snapshot in the group is kept additionally.</p>

<p>Please note that this command really only deletes the snapshot object in the repository, which is a reference to data stored there. In order to remove the unreferenced data after &quot;forget&quot; was run successfully, see the &quot;prune&quot; command.</p>

<p>Please also read the documentation for &quot;forget&quot; to learn about some important security considerations.</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was any error. Exit status is 3 if there was an error removing one or more snapshots. Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--keep-last</b>=0 	keep the last <b>n</b> snapshots (use 'unlimited' to keep all snapshots)</p>

<p><b>-H</b>, <b>--keep-hourly</b>=0 	keep the last <b>n</b> hourly snapshots (use 'unlimited' to keep all hourly snapshots)</p>

<p><b>-d</b>, <b>--keep-daily</b>=0 	keep the last <b>n</b> daily snapshots (use 'unlimited' to keep all daily snapshots)</p>

<p><b>-w</b>, <b>--keep-weekly</b>=0 	keep the last <b>n</b> weekly snapshots (use 'unlimited' to keep all weekly snapshots)</p>

<p><b>-m</b>, <b>--keep-monthly</b>=0 	keep the last <b>n</b> monthly snapshots (use 'unlimited' to keep all monthly snapshots)</p>

<p><b>-y</b>, <b>--keep-yearly</b>=0 	keep the last <b>n</b> yearly snapshots (use 'unlimited' to keep all yearly snapshots)</p>

<p><b>--keep-within</b>= 	keep snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-within-hourly</b>= 	keep hourly snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-within-daily</b>= 	keep daily snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-within-weekly</b>= 	keep weekly snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-within-monthly</b>= 	keep monthly snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-within-yearly</b>= 	keep yearly snapshots that are newer than <b>duration</b> (eg. 1y5m7d2h) relative to the latest snapshot</p>

<p><b>--keep-tag</b>=[] 	keep snapshots with this <b>taglist</b> (can be specified multiple times)</p>

<p><b>--unsafe-allow-remove-all</b>[=false] 	allow deleting all snapshots of a snapshot group</p>

<p><b>--host</b>=[] 	only consider snapshots for this <b>host</b> (can be specified multiple times, use empty string to unset default value) (default: $RESTIC_HOST)</p>

<p><b>--tag</b>=[] 	only consider snapshots including <b>tag[,tag,...]</b> (can be specified multiple times)</p>

<p><b>--path</b>=[] 	only consider snapshots including this (absolute) <b>path</b> (can be specified multiple times, snapshots must include all specified paths)</p>

<p><b>-c</b>, <b>--compact</b>[=false] 	use compact output format</p>

<p><b>-g</b>, <b>--group-by</b>=host,paths 	<b>group</b> snapshots by host, paths and/or tags, separated by comma (disable grouping with '')</p>

<p><b>-n</b>, <b>--dry-run</b>[=false] 	do not delete anything, just print what would be done</p>

<p><b>--prune</b>[=false] 	automatically run the 'prune' command if snapshots have been removed</p>

<p><b>--max-unused</b>=&quot;5%&quot; 	tolerate given <b>limit</b> of unused data (absolute value in bytes with suffixes k/K, m/M, g/G, t/T, a value in % or the word 'unlimited')</p>

<p><b>--max-repack-size</b>=&quot;&quot; 	stop after repacking this much data in total (allowed suffixes for <b>size</b>: k/K, m/M, g/G, t/T)</p>

<p><b>--repack-cacheable-only</b>[=false] 	only repack packs which are cacheable</p>

<p><b>--repack-uncompressed</b>[=false] 	repack all uncompressed data</p>

<p><b>--repack-smaller-than</b>=&quot;&quot; 	pack <b>below-limit</b> packfiles (allowed suffixes: m/M)</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for forget</p>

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
