---
title: "btrbk.conf(5)"
name: "btrbk-conf"
section: "5"
letter: "b"
url: "/docs/linux/man/5-btrbk-conf/"
description: "btrbk.conf – btrbk configuration file"
---

<p>btrbk.conf – btrbk configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/btrbk.conf
/etc/btrbk/btrbk.conf</code></pre><h2>DESCRIPTION</h2>
<p>The btrbk configuration file specifies which btrfs subvolumes on the filesystem are to be processed, what target subvolumes should be used to create the backups, and where the snapshots should be generated. The retention policy, as well as most other options can be defined either globally or within a section.</p>
<p>The options specified always apply to the last section encountered, superseding the values set in upper-level sections. This means that global options must be set before any sections are defined.</p>
<p>Blank lines are ignored. A hash character (#) starts a comment extending until end of line.</p> <h2>SECTIONS</h2>
<p><b>volume</b> &lt;volume-directory&gt;|&lt;url&gt; (optional)</p>
<p>Absolute path pointing to a btrfs file system containing the source subvolume(s) to be backed up. Usually the mount point of a btrfs filesystem mounted with the <i>subvolid=5</i> option.</p>
<p><b>subvolume</b> &lt;subvolume-name&gt;</p>
<p>Subvolume to be backed up, relative to the <i>&lt;volume-directory&gt;</i> of the <i>volume</i> section, or absolute if the <i>volume</i> section is omitted. Accepts wildcard character &quot;*&quot;.</p><p>Note that if this subvolume is btrfs root (id=5), it needs to have a valid UUID, which is not the case for file systems created with btrfs-progs &lt; 4.16.</p> <p><b>target</b> [send-receive|raw] &lt;target-directory&gt;|&lt;url&gt;</p>
<p>Target directory where the backup subvolumes are to be created. The optional target type defaults to “send-receive”, see TARGET TYPES below for details.</p><p>Multiple <i>target</i> sections are allowed, in any context: a <i>target</i> defined in <i>volume</i> or global context will be used for all underlying <i>subvolume</i> sections (hint: run &quot;btrbk list&quot; or &quot;btrbk config print&quot; to see the resulting configuration).</p> <p>If a <i>&lt;url&gt;</i> is specified, btrbk actions (shell commands) are executed remotely via ssh, using the SSH Options described below. Accepted formats are:</p>
 <pre>ssh://&lt;hostname&gt;[:&lt;port&gt;]/&lt;directory&gt;
&lt;hostname&gt;:&lt;directory&gt;</pre> <p>Where <i>&lt;hostname&gt;</i> is either a host name, an IPv4 address in dotted-decimal form, or an IP literal encapsulated within square brackets (e.g. &quot;[2001:db8::7]&quot;).</p>
<p>If you are connecting to virtual machines, consider configuring several <i>volume</i> sections for a <i>&lt;hostname&gt;</i>, with distinct <i>&lt;port&gt;</i> numbers for each machine.</p> <h2>OPTIONS</h2>
<p>The options described here can be specified in <i>global context</i> as well as <i>volume</i>, <i>subvolume</i> and <i>target</i> sections, unless stated otherwise.</p> <h3>Basic Options</h3>
<p><b>timestamp_format</b> short|long|long-iso</p>
<p>Timestamp format used as postfix for new snapshot subvolume names. Defaults to “long”.</p><p><b>short</b></p>
<p>YYYYMMDD[_N] (e.g. &quot;20150825&quot;, &quot;20150825_1&quot;)</p>
<p><b>long</b></p>
<p>YYYYMMDD&lt;T&gt;hhmm[_N] (e.g. &quot;20150825T1531&quot;)</p>
<p><b>long-iso</b></p>
<p>YYYYMMDD&lt;T&gt;hhmmss&amp;plusmn;hhmm[_N] (e.g. &quot;20150825T153123+0200&quot;)</p>
<p>Note that a postfix &quot;_N&quot; is appended to the timestamp if a snapshot or backup already exists with the timestamp of current date/time.</p>
<p>Use “long-iso” if you want to make sure that btrbk never creates ambiguous time stamps (which can happen if multiple snapshots are created during a daylight saving time clock change).</p>
<p>Note that using “long-iso” has implications on the scheduling, see Reference Time below.</p> <p><b>snapshot_dir</b> &lt;directory&gt;</p>
<p>Directory in which the btrfs snapshots are created, relative to <i>&lt;volume-directory&gt;</i> of the <i>volume</i> section, or absolute if the <i>volume</i> section is omitted. Note that btrbk does not automatically create this directory, and the snapshot creation will fail if it is not present.</p>
<p><b>snapshot_name</b> &lt;basename&gt;</p>
<p>Base name of the created snapshot (and backup). This option is only valid in the <i>subvolume</i> section. Defaults to <i>&lt;subvolume-name&gt;</i>.</p>
<p><b>snapshot_create</b> always|onchange|ondemand|no</p>
<p>If set to “always”, snapshots are always created. If set to “onchange”, snapshots are only created if the last snapshot is not up-to-date, i.e. the source subvolume has changed (more precisely: the btrfs generation has been increased) since the last snapshot was created. If set to “ondemand”, snapshots are only created if at least one target subvolume is reachable (useful if you are tight on disk space and you only need btrbk for backups to an external disk which is not always connected). If set to “no”, the snapshots are never created (useful if another instance of btrbk is taking care of snapshot creation). Defaults to “always”.</p>
<p><b>incremental</b> yes|no|strict</p>
<p>If set, incremental backups are created. If set to “strict”, non-incremental (initial) backups are never created, and incremental backups are restricted to <i>related parents</i> (by parent-uuid relationship). Defaults to “yes”.</p><p>Note that even if the parent-uuid chain is broken, snapshots and backups can still share data (which is especially true for backups created with <i>incremental</i> option enabled), and are perfectly suitable as parents for incremental send-receive operations. But as btrbk can not be certain about this, such operations are disallowed in &quot;incremental strict&quot; mode.</p> <p><b>noauto</b> yes|no</p>
<p>If set, the context is skipped by all btrbk actions unless explicitly enabled by a matching btrbk <i>&lt;filter&gt;</i> command line argument (e.g. &quot;btrbk run myfilter&quot;).</p> <h3>Grouping Options</h3>
<p><b>group</b> &lt;group-name&gt; [&lt;group-name&gt;]...</p>
<p>Add the current section (volume, subvolume or target) to user-defined groups, which can be used as filter for most btrbk commands (see btrbk(1) FILTER STATEMENTS). This option can be set multiple times within the same context.</p> <h3>Retention Policy Options</h3>
<p><b>preserve_day_of_week</b> monday|tuesday|...|sunday</p>
<p>Defines on what day a snapshot/backup is considered to be a &quot;weekly&quot; backup. Weekly, monthly and yearly backups are preserved on this day of week (see RETENTION POLICY below). Defaults to “sunday”.</p>
<p><b>preserve_hour_of_day</b> [0..23]</p>
<p>Defines after what time (in full hours since midnight) a snapshot/backup is considered to be a &quot;daily&quot; backup. Daily, weekly, monthly and yearly backups are preserved on this hour (see RETENTION POLICY below). Ignored on snapshots or backups without time information (<i>timestamp_format</i> <i>short</i>). Defaults to “0”.</p>
<p><b>snapshot_preserve</b> no|&lt;retention_policy&gt;</p>
<p>Set retention policy for snapshots (see RETENTION POLICY below). If set to “no”, preserve snapshots according to <i>snapshot_preserve_min</i> only. Defaults to “no”.</p><p>Note that <i>snapshot_preserve</i> has no effect if <i>snapshot_preserve_min</i> is set to “all” (the default).</p> <p><b>snapshot_preserve_min</b> all|latest|&lt;number&gt;{h,d,w,m,y}</p>
<p>Preserve all snapshots for a minimum amount of hours (h), days (d), weeks (w), months (m) or years (y), regardless of how many there are. If set to “all”, preserve all snapshots forever. If set to “latest”, preserve latest snapshot. Defaults to “all”.</p>
<p><b>target_preserve</b> no|&lt;retention_policy&gt;</p>
<p>Set retention policy for backups (see RETENTION POLICY below). If set to “no”, preserve backups according to <i>target_preserve_min</i> only. Defaults to “no”.</p><p>Note that <i>target_preserve</i> has no effect if <i>target_preserve_min</i> is set to “all” (the default).</p> <p><b>target_preserve_min</b> all|latest|no|&lt;number&gt;{h,d,w,m,y}</p>
<p>Preserve all backups for a minimum amount of hours (h), days (d), weeks (w), months (m) or years (y), regardless of how many there are. If set to “all”, preserve all backups forever. If set to “latest”, always preserve the latest backup (useful in conjunction with &quot;target_preserve no&quot;, if you want to keep the latest backup only). If set to “no”, only the backups following the <i>target_preserve</i> policy are created. Defaults to “all”.</p>
<p><b>archive_preserve</b> no|&lt;retention_policy&gt;</p>
<p>Set retention policy for archives (&quot;btrbk archive&quot; command), with same semantics as <i>target_preserve</i>.</p>
<p><b>archive_preserve_min</b> all|latest|no|&lt;number&gt;{h,d,w,m,y}</p>
<p>Set retention policy for archives (&quot;btrbk archive&quot; command), with same semantics as <i>target_preserve_min</i>.</p>
<p><b>archive_exclude</b> &lt;pattern&gt;</p>
<p>Exclude subvolumes matching &lt;pattern&gt; from archiving. The pattern accepts wildcard character &quot;*&quot;, and is matched against the end of the pathname.</p> <h3>SSH Options</h3>
<p><b>ssh_identity</b> &lt;file&gt;|no</p>
<p>Absolute path to a ssh identity file (private key). If not set, the ssh default is used (see <a href="/docs/linux/man/1-ssh/">ssh</a>(1), &quot;-i identity_file&quot;). Note that if the identity key is password protected and no authentication agent is used, btrbk will prompt for user input on every connection attempt.</p>
<p><b>ssh_user</b> &lt;username&gt;|no</p>
<p>Remote username for ssh. Defaults to “root”. Make sure the remote user is able to run &quot;btrfs&quot; with root privileges (see option <i>backend</i> for details). If set to “no”, the ssh default is used.</p>
<p><b>ssh_compression</b> yes|no</p>
<p>Enables or disables the compression of ssh connections. Defaults to “no”. Note that if <b>stream_compress</b> is enabled, ssh compression will always be disabled for send/receive operations.</p>
<p><b>ssh_cipher_spec</b> default|&lt;cipher_spec&gt;</p>
<p>Selects the cipher specification for encrypting the session (comma-separated list of ciphers in order of preference). See the &quot;-c cipher_spec&quot; option in <a href="/docs/linux/man/1-ssh/">ssh</a>(1) for more information. Defaults to “default” (the ciphers specified in <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)).</p> <h3>Data Stream Options</h3>
<p><b>stream_compress</b> &lt;compress_command&gt;|no</p>
<p>Compress the btrfs send stream before transferring it from/to remote locations. Defaults to “no”. If enabled, make sure that <i>&lt;compress_command&gt;</i> is available on the source and target hosts. Supported <i>&lt;compress_command&gt;</i>: gzip, pigz, bzip2, pbzip2, bzip3, xz, lzo, lz4, zstd.</p>
<p><b>stream_compress_level</b> default|&lt;number&gt;</p>
<p>Compression level for the specified <i>&lt;compress_command&gt;</i>. Refer to the related man-page for details (usually [1..9], where 1 means fastest compression). Defaults to “default” (the default compression level of <i>&lt;compress_command&gt;</i>).</p>
<p><b>stream_compress_long</b> default|&lt;number&gt;</p>
<p>Enable long distance matching for the specified <i>&lt;compress_command&gt;</i>. Refer to the related man-page for details. Only supported for &quot;zstd&quot;.</p>
<p><b>stream_compress_threads</b> default|&lt;number&gt;</p>
<p>Number of threads to use for &lt;compress_command&gt;. Only supported for &quot;pigz&quot;, &quot;pbzip2&quot;, &quot;bzip3&quot;, &quot;zstd&quot; and recent versions of &quot;xz&quot;.</p>
<p><b>stream_compress_adapt</b> default|&lt;number&gt;</p>
<p>Enable adaptive compression for &lt;compress_command&gt;. Only supported for &quot;zstd&quot; (version &gt;= 1.3.6).</p>
<p><b>stream_buffer</b> &lt;size&gt;|no</p>
<p>Add a buffer to the btrfs send stream (locally, on uncompressed data), with a maximum size of <i>&lt;size&gt;</i>. This can give a speed improvement (measured up to 20%) on both local or remote operations, but also increases system load. A suffix of &quot;k&quot;, &quot;m&quot;, &quot;g&quot;, or &quot;%&quot; can be added to <i>&lt;size&gt;</i> to denote kilobytes (*1024), megabytes, gigabytes, or a percentage of total physical memory. Defaults to “no”.</p><p>If enabled, make sure that the &quot;mbuffer&quot; command (at least version 20180505) is available on the host running btrbk. As of btrbk-0.29.0, <a href="/docs/linux/man/1-mbuffer/">mbuffer</a>(1) is used for both <i>rate_limit</i> and <i>stream_buffer</i> options:</p>
 <pre>mbuffer [-m &lt;stream_buffer&gt;] [-r &lt;rate_limit&gt;]</pre> <p>Note that <a href="/docs/linux/man/1-mbuffer/">mbuffer</a>(1) always reads defaults from &quot;/etc/mbuffer.rc&quot; and &quot;~/.mbuffer.rc&quot;.</p>
<p>Leave this option disabled if your main concern is a stable backup process: while recent versions of mbuffer have proven reliable, it is often desirable to keep things simple rather than adding an additional, multi-threaded process to the command pipe.</p> <p><b>stream_buffer_remote</b> &lt;size&gt;|no</p>
<p>Add a buffer on remote hosts (either source or target). Defaults to “no”.</p><p>Enable this if you prefer buffering on the remote side, or even on both sides: reasons for this depend on available memory, disk and cpu performance (btrfs send/receive, compression), as well as networking constraints.</p> <p><b>rate_limit</b> &lt;rate&gt;|no</p>
<p>Limit the read rate of the btrfs send stream to <i>&lt;rate&gt;</i> bytes per second (locally, on uncompressed send stream). A suffix of &quot;k&quot;, &quot;m&quot;, &quot;g&quot;, or &quot;t&quot; can be added to denote kilobytes (*1024), megabytes, and so on. Defaults to “no”. Note that <i>rate_limit</i> implicitly adds a stream buffer (see <i>stream_buffer</i> option above).</p>
<p><b>rate_limit_remote</b> &lt;rate&gt;|no</p>
<p>Add rate limit on remote hosts (either source or target). Defaults to “no”. Note that it usually does not make much sense to enable both <i>rate_limit</i> and <i>rate_limit_remote</i>.</p> <h3>System Options</h3>
<p><b>transaction_log</b> &lt;file&gt;|no</p>
<p>If set, all transactions (snapshot create, subvolume send-receive, subvolume delete) as well as abort messages are logged to &lt;file&gt;, in a space-separated table format: &quot;localtime type status target_url source_url parent_url message&quot;.</p>
<p><b>transaction_syslog</b> &lt;facility&gt;|no</p>
<p>If set, all transactions (as described in <i>transaction_log</i> above) are logged to syslog. The program name used in the messages is &quot;btrbk&quot;. Accepted parameters for <i>&lt;facility&gt;</i>: user, mail, daemon, auth, lpr, news, cron, authpriv, local0..local7.</p>
<p><b>lockfile</b> &lt;file&gt;|no</p>
<p>Create lockfile &lt;file&gt; on startup; checks lockfile before running any btrfs commands (using perl &quot;flock&quot;), and exits if the lock is held by another btrbk instance. Ignored on dryrun (<i>-n</i>, <i>--dry-run</i>). See also <i>--lockfile</i> command-line option.</p>
<p><b>backend</b> &lt;backend&gt;</p>
<p>Backend filesystem utilities to be used for btrfs specific operations. Available backends:</p><p><b>btrfs-progs</b></p>
<p>Default backend, btrfs commands are called as specified in <a href="/docs/linux/man/8-btrfs/">btrfs</a>(8) (e.g. &quot;btrfs subvolume show&quot;).</p>
<p><b>btrfs-progs-btrbk</b></p>
<p>btrfs commands are separated by a dash instead of a whitespace (e.g. &quot;btrfs-subvolume-show&quot; instead of &quot;btrfs subvolume show&quot;). Useful for setting suid or file capabilities (setcap) on specific btrfs commands, as implemented in <i></i> &lt;https://github.com/digint/btrfs-progs-btrbk&gt;.</p>
<p><b>btrfs-progs-sudo</b></p>
<p>btrfs commands are prefixed with &quot;sudo -n&quot; (e.g. &quot;sudo -n btrfs subvolume show&quot; instead of &quot;btrfs subvolume show&quot;). Make sure to have appropriate (root) permissions for the &quot;btrfs&quot; command groups as well as the &quot;readlink&quot; and &quot;test&quot; commands in /etc/sudoers.</p>
<p><b>btrfs-progs-doas</b></p>
<p>Similar to btrfs-progs-sudo, using prefix &quot;doas -n&quot;.</p>
<p>If you want to set this option for local or remote hosts only, set <b>backend_local</b> or <b>backend_remote</b> (e.g. &quot;backend_remote btrfs-progs-btrbk&quot;).</p>
<p>If you want to set this option for regular (non-root) user only, set <b>backend_local_user</b>.</p> <p><b>compat</b> &lt;compat-option&gt;...</p>
<p>Enable compatibility options. Available <i>compat-option</i>:</p><p><b>busybox</b></p>
<p>Use busybox compatible commands, at the expense of slight overhead while reading filesystem information.</p>
<p><b>ignore_receive_errors</b> <i>*experimental*</i></p>
<p>Tell <a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8) to not terminate on errors by setting &quot;--max-errors=0&quot; option. Print warnings instead.</p><p>A known use case for this are target hosts lacking xattr support (e.g. some Synology NAS), while the send-stream contains &quot;lsetxattr&quot; commands. Another case is targets failing to set otime, complaining with &quot;ERROR: attribute 12 requested but not present&quot;.</p>
<p>Note that there is <b>no guarantee that backups created with this</b> <b>option enabled can be restored at all</b>.</p> <p>If you want to set this option for local or remote hosts only, set <b>compat_local</b> or <b>compat_remote</b> (e.g. &quot;compat_remote busybox&quot;).</p> <p><b>cache_dir</b> &lt;directory&gt;</p>
<p>If set, cache extent maps for the &quot;btrbk extents&quot; command.</p> <h3>Btrfs Specific Options</h3>
<p><b>incremental_prefs</b> &lt;list-spec&gt;[:&lt;amount&gt;]...</p>
<p>Specify the preferences to determine the best common (correlated) parent and clone sources for incremental backups, by choosing from predefined candidate lists.</p><p>The <i>list-spec</i> defines from what candidate list the next parent/clone-src should be appended to a result list; <i>amount</i> defines how many (e.g. &quot;sro:1 sro:1&quot; is identical to &quot;sro:2&quot;), or all if omitted. Any candidate which is already in the results is dropped.</p>
<p>The resulting list of subvolumes is then used as parameters for the <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) command: the first for &quot;-p &lt;parent&gt;&quot;, all others for &quot;-c &lt;clone-src&gt;&quot;.</p>
<p>Available <i>list-spec</i> (candidate lists = filtered subsets of correlated subvolumes):</p>
<p><b>sro</b>,<b>srn</b></p>
<p>All from <i>snapshot_dir</i> matching <i>snapshot_name</i>, with parent_uuid relationship, sorted by btrbk timestamp (o=older n=newer).</p>
<p><b>sao</b>,<b>san</b></p>
<p>All from <i>snapshot_dir</i> matching <i>snapshot_name</i>, sorted by btrbk timestamp (o=older n=newer).</p>
<p><b>aro</b>,<b>arn</b></p>
<p>All from <i>incremental_resolve</i>, with parent_uuid relationship, sorted by cgen (o=older n=newer).</p>
<p>Defaults to &quot;sro:1 srn:1 sao:1 san:1 aro:1 arn:1&quot;. Note that for most operations the default resolves a single parent, as there usually are no newer snapshots, and all &quot;sro:1 sao:1 aro:1&quot; resolve to the same snapshot.</p>
<p>Example: &quot;defaults,sao,san,aro,arn&quot; takes the defaults, and adds clone sources for all (!) known candidates on the filesystem.</p> <p><b>incremental_clones</b> yes|no</p>
<p>If enabled, btrbk adds &quot;-c &lt;clone-src&gt;&quot; to the <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) command for all correlated subvolumes resolved by <i>incremental_prefs</i>. If disabled, only &quot;-p &lt;parent&gt;&quot; is used. Defaults to “yes”.</p>
<p><b>incremental_resolve</b> mountpoint|directory</p>
<p>Specifies where to search for the best common parent for incremental backups. If set to “mountpoint”, use parents in the filesystem tree below the mount point of the snapshot and target directory. If set to “directory”, use parents strictly below snapshot/target directories. Set this to “directory” if you get access problems (when not running btrbk as root). Defaults to “mountpoint”.</p>
<p><b>btrfs_commit_delete</b> yes|no</p>
<p>If set, wait for the transaction commit at the end of each snapshot or backup deletion (sets <i>--commit-each</i> option for &quot;btrfs subvolume delete&quot;). Defaults to “no”.</p>
<p><b>send_protocol</b> &lt;number&gt;|no <i>*experimental*</i></p>
<p>Use btrfs send protocol version N. If enabled on <i>target</i>, btrbk adds &quot;--proto &lt;number&gt;&quot; to the <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) command. Defaults to “no” (btrfs default).</p>
<p><b>send_compressed_data</b> yes|no <i>*experimental*</i></p>
<p>Send data that is compressed on the filesystem directly without decompressing it. This requires protocol version 2 or higher (btrfs-progs &gt;= 5.19), and implies &quot;send_protocol 2&quot;. If enabled on <i>target</i>, btrbk adds &quot;--compressed-data&quot; to the <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8) command. Defaults to “no” (btrfs default).</p>
<p><b>snapshot_qgroup_destroy</b> yes|no <i>*experimental*</i></p>  <p><b>target_qgroup_destroy</b> yes|no <i>*experimental*</i></p>  <p><b>archive_qgroup_destroy</b> yes|no <i>*experimental*</i></p>
<p>Whenever a subvolume is deleted, also destroy corresponding default qgroup &quot;0/&lt;subvol-id&gt;&quot;. Only useful if you have enabled btrfs quota support. See also: <i></i> &lt;https://bugzilla.kernel.org/show_bug.cgi?id=91751&gt;</p> <h3>Informative Options</h3>
<p><b>warn_unknown_targets</b> yes|no</p>
<p>If set, prints a warning if btrbk encounters a target subvolume at a unknown location (i.e. not following btrbk naming scheme, or outside the target directory). Defaults to “no”.</p> <h2>RETENTION POLICY</h2>
<p>Retention policies are defined individually for snapshots, backups and archives (summarized as &quot;backups&quot; in the following text), using a combination of:</p>
<p><b>*_preserve_min</b> all|latest|no|&lt;number&gt;{h,d,w,m,y}</p>
<p>Amount of time (duration) in which all backups are preserved.</p>
<p><b>*_preserve</b> no|&lt;retention_policy&gt;</p>
<p>Schedule (single points in time) for which individual backups are preserved.</p>
<p>Note that if &quot;preserve_min&quot; is set to “all” (the default), any setting of &quot;preserve&quot; obviously has no effect.</p>
<p>The format for <i>&lt;retention_policy&gt;</i> is:</p>
 <pre>[&lt;hourly&gt;h] [&lt;daily&gt;d] [&lt;weekly&gt;w] [&lt;monthly&gt;m] [&lt;yearly&gt;y]</pre> <p><b>hourly</b></p>
<p>Defines how many hours back hourly backups should be preserved. The first backup of an hour is considered an hourly backup.</p>
<p><b>daily</b></p>
<p>Defines how many days back daily backups should be preserved. The first backup of a day (starting at <i>preserve_hour_of_day</i>) is considered a daily backup.</p>
<p><b>weekly</b></p>
<p>Defines how many weeks back weekly backups should be preserved. The first daily backup created at <i>preserve_day_of_week</i> (or the first backup in this week if none was made on the exact day) is considered as a weekly backup.</p>
<p><b>monthly</b></p>
<p>Defines how many months back monthly backups should be preserved. Every first weekly backup in a month is considered a monthly backup.</p>
<p><b>yearly</b></p>
<p>Defines for how many years back yearly backups should be preserved. Every first monthly backup in a year is considered a yearly backup.</p>
<p>Use an asterisk for “all” (e.g. &quot;target_preserve 60d *m&quot; states: &quot;preserve daily backups for 60 days back, and all monthly backups&quot;).</p>
<p>Hint: Run btrbk with the <i>-S</i>, <i>--print-schedule</i> option to get a comprehensive output of the scheduler results.</p> <h3>Reference Time</h3>
<p>The local time on the host running btrbk defines the reference time for all date/time calculations, especially for &quot;beginning of a day&quot;, and as a consequence for the first daily, weekly, monthly or yearly backups. The local time on remote hosts (ssh source/target) is never used.</p>
<p>Unless &quot;timestamp_format long-iso&quot; is set, daily backups are preserved at &quot;preserve_hour_of_day&quot; (defaults to midnight) of the respective time zone (and not for &quot;00:00 UTC&quot;, which would be &quot;14:00&quot; in Honolulu). This becomes relevant for setups with multiple btrbk instances, e.g. many snapshot-only instances (spread around the world), and a fetch-only instance on the backup server.</p>
<p>Caveat:</p>

<p>•If &quot;timestamp_format long-iso&quot; is set, each btrbk instance on has a different interpretation of &quot;first in day&quot;. Make sure to run btrbk with the same time zone on every host, e.g. by setting the TZ environment variable (see <a href="/docs/linux/man/3-tzset/">tzset</a>(3)).</p> <h2>TARGET TYPES</h2>
<p><b>send-receive</b></p>
<p>Backup to a btrfs filesystem, using &quot;btrfs send/receive&quot;. This is the recommended (standard) target type. The <i>&lt;target-directory&gt;</i> must be an absolute path and point to a subvolume or directory within a btrfs file system. See <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8), <a href="/docs/linux/man/8-btrfs-receive/">btrfs-receive</a>(8).</p>
<p><b>raw</b> <i>*experimental*</i></p>
<p>Backup to a raw (filesystem independent) file from the output of <a href="/docs/linux/man/8-btrfs-send/">btrfs-send</a>(8), with optional compression and encryption.</p><p>Note that the target preserve mechanism is currently disabled for incremental raw backups (btrbk does not delete any incremental raw files)!</p>
<p>Raw backups consist of two files: the main data file containing the btrfs send stream, and a sidecar file &quot;.info&quot; containing metadata:</p>
 <pre>&lt;snapshot-name&gt;.&lt;timestamp&gt;[_N].btrfs[.gz|.bz2|...][.gpg]
&lt;snapshot-name&gt;.&lt;timestamp&gt;[_N].btrfs[.gz|.bz2|...][.gpg].info</pre> <p>For <i>incremental</i> backups (&quot;incremental yes&quot;), please note that:</p>

<p>•As soon as a single <i>incremental</i> backup file is lost or corrupted, all later incremental backups become invalid, as there is no common parent for the subsequent incremental images anymore. This might be a good compromise for a vacation backup plan, but for the long term make sure that a non-incremental backup is triggered from time to time.</p>

<p>•There is currently no support for rotation of incremental backups: if <i>incremental</i> is set, a full backup must be triggered manually from time to time in order to be able to delete old backups.</p>
<p>Additional options for raw targets:</p>
<p><b>raw_target_compress</b> &lt;compress_command&gt;|no</p>
<p>Compression algorithm to use for raw backup target. Supported <i>&lt;compress_command&gt;</i>: gzip, pigz, bzip2, pbzip2, bzip3, xz, lzo, lz4, zstd.</p>
<p><b>raw_target_compress_level</b> default|&lt;number&gt;</p>
<p>Compression level for the specified &lt;compress_command&gt;.</p>
<p><b>raw_target_compress_long</b> default|&lt;number&gt;</p>
<p>Enable long distance matching for the specified <i>&lt;compress_command&gt;</i>.</p>
<p><b>raw_target_compress_threads</b> default|&lt;number&gt;</p>
<p>Number of threads to use for &lt;compress_command&gt;.</p>
<p><b>raw_target_split</b> &lt;size&gt;|no</p>
<p>Split the raw backup file into pieces of size <i>&lt;size&gt;</i>.</p>
<p><b>raw_target_block_size</b> &lt;number&gt;</p>
<p>Block size to use for writing the raw backup file. Defaults to “128K”.</p>
<p><b>raw_target_encrypt</b> gpg|openssl_enc|no</p>
<p>If enabled, encrypt the target raw file using gpg or openssl_enc.</p>
<p>Additional options for &quot;raw_target_encrypt gpg&quot;:</p>
<p><b>gpg_keyring</b> &lt;file&gt;</p>
<p>Keyring to use for gpg, e.g. &quot;/etc/btrbk/gpg/pubring.kbx&quot;.</p>
<p><b>gpg_recipient</b> &lt;name&gt;...</p>
<p>Encrypt for user id <i>&lt;name&gt;</i> (email address).</p>
<p>Additional options for &quot;raw_target_encrypt openssl_enc&quot; (<i>very</i> <i>experimental</i>):</p>
<p><b>openssl_ciphername</b> &lt;name&gt;</p>
<p>Defaults to “aes-256-cbc”.</p>
<p><b>openssl_iv_size</b> &lt;size-in-bytes&gt;|no</p>
<p>Depends on selected cipher.</p>
<p><b>openssl_keyfile</b> &lt;file&gt;|no</p>
<p>Point to a key file in hex (absolute path). Example key file creation (256bit key):</p> <pre>  # dd if=/dev/urandom bs=1 count=32 \
    | od -x -A n \
    | tr -d &quot;[:space:]&quot; &gt; /path/to/keyfile</pre> <p><b>kdf_backend</b> &lt;file&gt;|no</p>
<p>KDF backend to be executed, e.g. &quot;/usr/share/btrbk/scripts/kdf_pbkdf2.py&quot;.</p>
<p><b>kdf_keysize</b> &lt;size-in-bytes&gt;</p>
<p>Defaults to “32”.</p>
<p><b>kdf_keygen</b> once|each</p>
<p>Defaults to “once”.</p> <h2>AVAILABILITY</h2>
<p>Please refer to the btrbk project page <b></b><b></b><i></i><b> &lt;https://digint.ch/btrbk/&gt;</b><i></i> <i>for further details.</i></p> <h2>SEE ALSO</h2>
<p><b>btrbk</b>(1)</p> <h2>AUTHOR</h2>
<p>Axel Burri <i></i> &lt;axel@tty0.ch&gt;</p>
