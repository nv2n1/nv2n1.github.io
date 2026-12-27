---
title: "restic-mount(1)"
name: "restic-mount"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restic-mount/"
description: "restic-mount – Mount the repository"
---

<p>restic-mount – Mount the repository</p>

 <h2>SYNOPSIS</h2>
<pre><code>restic mount [flags] mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;mount&quot; command mounts the repository read-only via FUSE at the given mountpoint.</p>

 <h2>Snapshot Directories</h2>
<p>If you need a different template for directories that contain snapshots, you can pass a time template via --time-template and path templates via --path-template.</p>

<p>Example time template without colons:</p>

<pre>--time-template &quot;2006-01-02_15-04-05&quot;
</pre>

<p>You need to specify a sample format for exactly the following timestamp:</p>

<pre>Mon Jan 2 15:04:05 -0700 MST 2006
</pre>

<p>For details please see the documentation for time.Format() at: <br/> https://godoc.org/time#Time.Format</p>

<p>For path templates, you can use the following patterns which will be replaced: <br/> %i by short snapshot ID <br/> %I by long snapshot ID <br/> %u by username <br/> %h by hostname <br/> %t by tags <br/> %T by timestamp as specified by --time-template</p>

<p>The default path templates are: <br/> &quot;ids/%i&quot; <br/> &quot;snapshots/%T&quot; <br/> &quot;hosts/%h/%T&quot; <br/> &quot;tags/%t/%T&quot;</p>

 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if the command was successful. Exit status is 1 if there was any error. Exit status is 10 if the repository does not exist. Exit status is 11 if the repository is already locked. Exit status is 12 if the password is incorrect.</p>

 <h2>OPTIONS</h2>
<p><b>--allow-other</b>[=false] 	allow other users to access the data in the mounted directory</p>

<p><b>-h</b>, <b>--help</b>[=false] 	help for mount</p>

<p><b>-H</b>, <b>--host</b>=[] 	only consider snapshots for this <b>host</b> (can be specified multiple times, use empty string to unset default value) (default: $RESTIC_HOST)</p>

<p><b>--no-default-permissions</b>[=false] 	for 'allow-other', ignore Unix permissions and allow users to read all snapshot files</p>

<p><b>--owner-root</b>[=false] 	use 'root' as the owner of files and dirs</p>

<p><b>--path</b>=[] 	only consider snapshots including this (absolute) <b>path</b> (can be specified multiple times, snapshots must include all specified paths)</p>

<p><b>--path-template</b>=[] 	set <b>template</b> for path names (can be specified multiple times)</p>

<p><b>--tag</b>=[] 	only consider snapshots including <b>tag[,tag,...]</b> (can be specified multiple times)</p>

<p><b>--time-template</b>=&quot;2006-01-02T15:04:05Z07:00&quot; 	set <b>template</b> to use for times</p>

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
