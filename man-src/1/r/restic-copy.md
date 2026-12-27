---
title: "restic-copy(1)"
name: "restic-copy"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-copy/"
description: "restic-copy – Copy snapshots from one repository to another"
---

<p>restic-copy – Copy snapshots from one repository to another</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic copy [flags] [snapshotID ...]</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;copy&quot; command copies one or more snapshots from one repository to another.</p>

<p>NOTE: This process will have to both download (read) and upload (write) the entire snapshot(s) due to the different encryption keys used in the source and destination repositories. This /may incur higher bandwidth usage and costs/ than expected during normal backup runs.</p>

<p>NOTE: The copying process does not re-chunk files, which may break deduplication between the files copied and files already stored in the destination repository. This means that copied files, which existed in both the source and destination repository, /may occupy up to twice their space/ in the destination repository. This can be mitigated by the &quot;--copy-chunker-params&quot; option when initializing a new destination repository using the &quot;init&quot; command.</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was any error. Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>--from-insecure-no-password</b>[=false] 	use an empty password for the source repository (insecure)</p>

<p><b>--from-key-hint</b>=&quot;&quot; 	key ID of key to try decrypting the source repository first (default: $RESTIC_FROM_KEY_HINT)</p>

<p><b>--from-password-command</b>=&quot;&quot; 	shell <b>command</b> to obtain the source repository password from (default: $RESTIC_FROM_PASSWORD_COMMAND)</p>

<p><b>--from-password-file</b>=&quot;&quot; 	<b>file</b> to read the source repository password from (default: $RESTIC_FROM_PASSWORD_FILE)</p>

<p><b>--from-repo</b>=&quot;&quot; 	source <b>repository</b> to copy snapshots from (default: $RESTIC_FROM_REPOSITORY)</p>

<p><b>--from-repository-file</b>=&quot;&quot; 	<b>file</b> from which to read the source repository location to copy snapshots from (default: $RESTIC_FROM_REPOSITORY_FILE)</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for copy</p>

<p><b>-H</b>, <b>--host</b>=[] 	only consider snapshots for this <b>host</b> (can be specified multiple times, use empty string to unset default value) (default: $RESTIC_HOST)</p>

<p><b>--path</b>=[] 	only consider snapshots including this (absolute) <b>path</b> (can be specified multiple times, snapshots must include all specified paths)</p>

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
