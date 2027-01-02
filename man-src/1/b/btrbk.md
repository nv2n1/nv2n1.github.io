---
title: "btrbk(1)"
name: "btrbk"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btrbk/"
description: "btrbk – backup tool for btrfs subvolumes"
---

<p>btrbk – backup tool for btrfs subvolumes</p> <h2>SYNOPSIS</h2>
<pre><code>btrbk [-h|--help] [--version]
      [-c|--config &lt;file&gt;] [-n|--dry-run] [--exclude &lt;filter&gt;]
      [-p|--preserve] [--preserve-snapshots] [--preserve-backups]
      [-v|--verbose] [-q|--quiet] [-l|--loglevel &lt;level&gt;]
      [-t|--table] [-L|--long] [-1|--single-column]
      [--format &lt;output-format&gt;] [--pretty]
      [-S|--print-schedule] [--progress]
      [--lockfile &lt;file&gt;]
      [--override &lt;config_option&gt;=&lt;value&gt;]
      &lt;command&gt; [[--] &lt;filter&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>btrbk</b> is a backup tool for btrfs subvolumes, taking advantage of btrfs specific capabilities to create atomic snapshots and transfer them incrementally to a target btrfs filesystem. It is able to perform backups from one source to multiple destinations.</p>
<p>For most operations, <b>btrbk</b> requires <i>root privileges</i> to run correctly. Alternatively, consider using &quot;btrfs-progs-sudo&quot; or &quot;btrfs-progs-btrbk&quot; backends, both of which allows you to run btrbk as a regular user. Refer to configuration option <i>backend</i> in btrbk.conf(5) for more details.</p> <h3>Snapshots and Backups</h3>
<p>Snapshots as well as backup subvolumes are created in the form:</p>
 <pre>&lt;snapshot-name&gt;.&lt;timestamp&gt;[_N]</pre> <p>Where <i>&lt;snapshot-name&gt;</i> is identical to the source subvolume name, unless the configuration option <i>snapshot_name</i> is set. <i>&lt;timestamp&gt;</i> is a timestamp describing the creation time (local time of the host running btrbk) of the snapshot/backup. The format can be configured using the <i>timestamp_format</i> option, refer to btrbk.conf(5) for details. If multiple snapshots/backups are created on the same date/time, <i>N</i> will be incremented on each snapshot, starting at 1.</p>
<p>If a snapshot or backup does not match the naming scheme above (e.g. if it has been renamed manually), btrbk will leave it untouched.</p>
<p>Note that in btrfs terminology, a <i>snapshot</i> is a “subvolume with a given initial content of the original subvolume” (showing a parent-uuid, see <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8)), and they can be read-write (default) or read-only. In btrbk terminology, <i>snapshot</i> means “read-only btrfs snapshot”, and <i>backup</i> means “read-only subvolume created with send/receive” (showing a received-uuid).</p> <h2>OPTIONS</h2>
<p>-h, --help</p>
<p>Prints the synopsis and a list of the commands.</p>
<p>--version</p>
<p>Prints the btrbk version.</p>
<p>-c, --config &lt;file&gt;</p>
<p>Read the configuration from &lt;file&gt;.</p>
<p>-n, --dry-run</p>
<p>Don’t run anything that would alter the filesystem, just show the snapshots and backup subvolumes that would be created/deleted by the <b>run</b>, <b>snapshot</b>, <b>resume</b>, <b>prune</b>, <b>archive</b> and <b>clean</b> commands. Use in conjunction with <i>-l debug</i> to see the btrfs commands that would be executed.</p>
<p>--exclude &lt;filter&gt;</p>
<p>Exclude configured sections matching <i>&lt;filter&gt;</i>. See FILTER STATEMENTS below.</p>
<p>-p, --preserve</p>
<p>Preserve all snapshots and backups. Skips deletion of any snapshots and backups, even if specified in the configuration file (shortcut for &quot;--preserve-snapshots --preserve-backups&quot;).</p>
<p>--preserve-snapshots</p>
<p>Preserve all snapshots. Skips deletion of any snapshots, even if specified in the configuration file.</p>
<p>--preserve-backups</p>
<p>Preserve all backups. Skips deletion of any backups, even if specified in the configuration file.</p>
<p>--wipe</p>
<p>Ignore configured snapshot retention policy, delete all but the latest snapshots instead. All snapshots needed for incremental backup (latest common) are also preserved. Useful if you are getting low on disk space (ENOSPC).</p>
<p>-v, --verbose</p>
<p>Increase the logging level, see &quot;--loglevel&quot;.</p>
<p>-q, --quiet</p>
<p>Quiet operation. If set, btrbk does not print the summary after executing the <b>run</b>, <b>snapshot</b>, <b>resume</b>, <b>prune</b>, or <b>archive</b> commands.</p>
<p>-l, --loglevel &lt;level&gt;</p>
<p>Set the level of verbosity for the stderr logging. Accepted levels are: error, warn, info, debug, and trace. Default is info.</p>
<p>-t, --table</p>
<p>Print output in table format (shortcut for &quot;--format=table&quot;).</p>
<p>-L, --long</p>
<p>Print output in long table format (shortcut for &quot;--format=long&quot;).</p>
<p>-1, --single-column</p>
<p>Print output as single column (not available for all commands).</p>
<p>--format table|long|raw|col:[h:]&lt;columns&gt;</p>
<p>Print output in specified format. If set to &quot;raw&quot;, prints space-separated, quoted key=value pairs (machine readable).</p><p>If set to &quot;col:&quot;, prints only the &lt;columns&gt; specified (comma-separated list). Header lines are ommitted if the &quot;h:&quot; modifier is present. Columns prefixed with &quot;-&quot; are collapsed if empty. Columns postfixed with &quot;:RALIGN&quot; are right-aligned.</p> <p>--pretty</p>
<p>Print table output with lowercase, underlined column headings (instead of single-line uppercase headings).</p>
<p>-S, --print-schedule</p>
<p>Print detailed scheduler information on <b>run</b>, <b>snapshot</b>, <b>resume</b>, <b>prune</b> and <b>archive</b> commands. Use the <i>--format</i> command line option to switch between different output formats.</p>
<p>--progress</p>
<p>Show progress bar on send-receive operation. Requires &quot;mbuffer&quot; command (version &gt;= 20180505) installed on the host running btrbk.</p>
<p>--lockfile &lt;file&gt;</p>
<p>Create lockfile &lt;file&gt; on startup; checks lockfile before running any btrfs commands (using perl &quot;flock&quot;), and exits if the lock is held by another btrbk instance. Overrides configuration option &quot;lockfile&quot;. Ignored on dryrun (<i>-n</i>, <i>--dry-run</i>).</p>
<p>--override &lt;config_option&gt;=&lt;value&gt;</p>
<p>Override a configuration option &lt;config_option&gt; with &lt;value&gt;. Globally, for ALL contexts. Use with care!</p> <h2>COMMANDS</h2> <h3>Actions</h3>
<p>The following commands are used to create snapshots and/or backups. All actions can operate in dry-run mode (<i>-n</i>, <i>--dry-run</i>). Use the <i>--format</i> command line option to switch between different output formats.</p>
<p>See section RETENTION POLICY in <b>btrbk.conf</b>(5) for information on configuring the retention policy.</p>
<p><b>run</b> [filter...]</p>
<p>Perform snapshot and backup operations as specified in the configuration file. If the optional [filter...] arguments are present, snapshots and backups are only performed for the subvolumes/targets matching a filter statement (see FILTER STATEMENTS below).</p><p><b>Step 0: Read Data</b></p>
<p>Read information from the source and target btrfs filesystems in order to perform sanity checks and identify parent/child and received-from relationships.</p>
<p><b>Step 1: Create Snapshots</b></p>
<p>If the checks succeed, btrbk creates snapshots for the source subvolumes specified in the configuration file, according to the <i>snapshot_create</i> option.</p>
<p><b>Step 2: Create Backups</b></p>
<p>For each specified target, btrbk creates the backups as follows: After comparing the backups to the source snapshots, btrbk transfers all missing snapshots needed to satisfy the configured target retention policy, incrementally from the latest common parent subvolume found. If no common parent subvolume is found (or if the <i>incremental</i> option is set to “no”), a full (non-incremental) backup is created.</p>
<p><b>Step 3: Delete Backups</b></p>
<p>Unless the -p, --preserve or --preserve-backups option is set, backup subvolumes that are not preserved by their configured retention policy will be deleted. Note that the latest snapshot/backup pair are always preserved, regardless of the retention policy.</p>
<p><b>Step 4: Delete Snapshots</b></p>
<p>Unless the -p, --preserve or --preserve-snapshots option is set, snapshots that are not preserved by their configured retention policy will be deleted. Note that the latest snapshot (the one created in step 1) as well as the latest snapshot/backup pair are always preserved, regardless of the retention policy. If any target is unreachable or has errors, all snapshots are preserved in order not to break the incremental chain.</p> <p><b>dryrun</b> [filter...]</p>
<p>Don’t run any btrfs commands that would alter the filesystem, just show the snapshots and backup subvolumes that would be created/deleted by the <b>run</b> command. Use in conjunction with <i>-l</i> <i>debug</i> to see the btrfs commands that would be executed.</p>
<p><b>snapshot</b> [filter...]</p>
<p>Snapshot only: skips backup creation and deletion (steps 2 and 3). Use in conjunction with -p, --preserve (or --preserve-snapshots) if you also want to skip snapshot deletion (step 4).</p><p>Note that snapshot deletion is skipped if the target is not accessible, as it is still required in order to determine the latest snapshot/backup pair (which is always preserved, regardless of the retention policy).</p> <p><b>resume</b> [filter...]</p>
<p>Resume backups: skips snapshot creation (step 1), transfers and deletes snapshots/backups in order to satisfy their configured retention policy. Use in conjunction with -p, --preserve, --preserve-backups, --preserve-snapshots if you want to skip backup and/or snapshot deletion (steps 3, 4).</p>
<p><b>prune</b> [filter...]</p>
<p>Prune snapshots and backups: skips snapshot and backup creation (steps 1, 2), only deletes snapshots and backups in order to satisfy their configured retention policy. Useful for cleaning the disk after changing the retention policy. Use in conjunction with --preserve-backups, --preserve-snapshots if you want to skip backup or snapshot deletion (steps 3, 4).</p><p>Note that deletion is skipped if source or target is not accessible, as it is still required in order to determine the latest snapshot/backup pair (which is always preserved, regardless of the retention policy).</p> <p><b>archive</b> &lt;source&gt; &lt;target&gt; [--raw]</p>
<p>Recursively copy all subvolumes created by btrbk from &lt;source&gt; to &lt;target&gt; directory, optionally rescheduled using <i>archive_preserve_*</i> configuration options. Also creates directory tree on &lt;target&gt;. Useful for creating extra archive copies (clones) from your backup disks. Note that you can continue using btrbk after swapping your backup disk with the archive disk.</p><p>If you want to use nested subvolumes on the target filesystem, you need to create them by hand (e.g. by running &quot;btrfs subvolume create &lt;target&gt;/dir&quot;). Check the output of --dry-run if unsure.</p>
<p>Note that this feature needs a <b>linux kernel &gt;=4.4</b> to work correctly!</p>
<p>If <i>--raw</i> option is set, creates raw targets (experimental, see btrbk.conf(5), TARGET TYPES).</p> <p><b>clean</b> [filter...]</p>
<p>Delete incomplete (garbled) backups. Incomplete backups can be left behind on network errors or kill signals while a send/receive operation is ongoing, and are identified by the &quot;received_uuid&quot; flag not being set on a target (backup) subvolume.</p>
<p>The following table gives a quick overview of the action commands and resulting snapshot creation (S+), backup creation (B+), snapshot deletion (S-), and backup deletion (B-):</p>
 <pre>Command   Option                 S+ B+ S- B-
--------------------------------------------
run                              x  x  x  x
run       --preserve             x  x
run       --preserve-snapshots   x  x     x
run       --preserve-backups     x  x  x
snapshot                         x     x
snapshot  --preserve             x
resume                              x  x  x
resume    --preserve                x
resume    --preserve-snapshots      x     x
resume    --preserve-backups        x  x
prune                                  x  x
prune     --preserve-snapshots            x
prune     --preserve-backups           x</pre> <h3>Informative Commands</h3>
<p>The following commands are informative only, and will not alter the file system.</p>
<p><b>stats</b> [filter...]</p>
<p>Print statistics of snapshot and backup subvolumes. Optionally filtered by [filter...] arguments (see FILTER STATEMENTS below).</p>
<p><b>list</b> &lt;subcommand&gt; [filter...]</p>
<p>Print information defined by &lt;subcommand&gt; in a tabular form. Optionally filtered by [filter...] arguments (see FILTER STATEMENTS below).</p><p>Available subcommands (default “all”):</p>
<p><b>all</b></p>
<p>List all snapshots and backups created by btrbk.</p>
<p><b>snapshots</b></p>
<p>List all snapshots created by btrbk.</p>
<p><b>backups</b></p>
<p>List all backups (and correlated snapshots) created by btrbk.</p>
<p><b>latest</b></p>
<p>List most recent common snapshot/backup pair, or most recent snapshot if no common found.</p>
<p><b>config</b></p>
<p>List configured source/snapshot/target relations.</p>
<p><b>source</b></p>
<p>List configured source/snapshot relations.</p>
<p><b>volume</b></p>
<p>List configured volume sections.</p>
<p><b>target</b></p>
<p>List configured targets.</p>
<p>Use the <i>--format</i> command line option to switch between different output formats.</p> <p><b>usage</b> [filter...]</p>
<p>Print filesystem usage information for all source/target volumes, optionally filtered by [filter...] arguments (see FILTER STATEMENTS below). Note that the &quot;free&quot; value is an estimate of the amount of data that can still be written to the file system.</p>
<p><b>origin</b> &lt;subvolume&gt;</p>
<p>Print the subvolume origin tree: Shows the parent-child relationships as well as the received-from information. Use the <i>--format</i> command line option to switch between different output formats.</p>
<p><b>diff</b> &lt;from&gt; &lt;to&gt;</p>
<p>List the modified files since generation (transid) of subvolume &lt;from&gt; in subvolume &lt;to&gt;. Columns:</p> <pre>SIZE   file was modified for a total of SIZE bytes
COUNT  file was modified in COUNT generations
FLAGS  &quot;+&quot;  file accessed at offset 0 (at least once)
       &quot;c&quot;  COMPRESS flag is set (at least once)
       &quot;i&quot;  INLINE flag is set (at least once)</pre> <p><b>extents</b> [diff] &lt;subvolume&gt;... [exclusive &lt;subvolume&gt;...]</p>
<p>Print accurate disk space usage and diff based on extent data (FIEMAP ioctl, slow!).</p><p>Subvolumes following the <i>exclusive</i> keyword are added to a separate set, and additional set-exclusive data is printed at the end of the list. This gives a hint of how much data will be freed if deleting all subvolumes in the set. Example:</p>
 <pre>btrbk extents diff /backup/data.* exclusive /backup/data.2010*</pre> <p>The EXCLUSIVE column shows the set-exclusive data of all other listed (!) subvolumes (relative complement of block regions). Provided that all related subvolumes (holding references to extents) are also listed, this amount of disk space would be freed when deleting the subvolume.</p>
<p>The DIFF column shows the data added to the previous subvolume (relative complement of block regions).</p>
<p>If called with the <i>--related</i> option, btrbk also lists all related subvolumes. This is not recommended for backups, as parent-uuid relations break for received subvolumes as soon as an intermediate subvolume is deleted.</p>
<p>Note that reading all extents is a disk-intensive task, expect long execution times and high ram usage. Consider setting <i>cache_dir</i>.</p> <p><b>ls</b> &lt;path&gt;|&lt;url&gt;...</p>
<p>List all btrfs subvolumes below &lt;path&gt;. Use the <i>--format</i> command line option to switch between different output formats. See lsbtr(1).</p>
<p><b>config</b> print|print-all</p>
<p>Prints the parsed configuration file.</p> <h2>FILTER STATEMENTS</h2>
<p>Filter arguments are accepted in form:</p>
<p>&lt;group-name&gt;</p>
<p>Matches the <i>group</i> configuration option of <i>volume</i>, <i>subvolume</i> or <i>target</i> sections.</p>
<p>&lt;hostname&gt;[:&lt;port&gt;]</p>
<p>Matches the <i>hostname</i> portion from <i>&lt;url&gt;</i> of <i>volume</i> or <i>target</i> sections.</p>
<p>&lt;directory&gt;|&lt;url&gt;</p>
<p>Matches <i>volume</i>, <i>subvolume</i> or <i>target</i> sections by either relative or absolute path (if starting with &quot;/&quot; or &quot;ssh://&quot; or &quot;&lt;hostname&gt;:/&quot;), accepting wildcard character &quot;*&quot;. Relative paths are matched against the end of the pathname. Either:</p><p>&lt;volume-directory&gt;</p>
<p>Matches <i>volume</i> sections.</p>
<p>&lt;volume-directory&gt;/&lt;subvolume-name&gt;</p>
<p>Matches <i>subvolume</i> sections.</p>
<p>&lt;volume-directory&gt;/&lt;snapshot-dir&gt;/&lt;snapshot-name&gt;</p>
<p>Matches <i>subvolume</i> sections defining snapshots with the configured <i>snapshot_dir</i> and <i>snapshot_name</i>.</p>
<p>&lt;target-directory&gt;</p>
<p>Matches <i>target</i> sections.</p>
<p>&lt;target-directory&gt;/&lt;snapshot-name&gt;</p>
<p>Matches <i>target</i> sections within <i>subvolume</i> sections defining snapshots with the configured <i>snapshot_name</i>.</p>
<p>Accepted formats for <i>&lt;url&gt;</i> are:</p>
 <pre>ssh://&lt;hostname&gt;[:&lt;port&gt;]/&lt;directory&gt;
&lt;hostname&gt;:&lt;directory&gt;</pre> <p>Note that for <b>run</b> and <b>snapshot</b> commands, a filter matching a <i>target</i> configuration section also enables snapshot creation of the surrounding <i>subvolume</i> section. If this is not desired, consider running <b>snapshot</b> and <b>resume</b> commands separately.</p>
<p>Filter statements can match multiple times (e.g. on group as well as host name). In such a case, all matches are processed.</p> <h2>FILES</h2>
<p>/etc/btrbk.conf, /etc/btrbk/btrbk.conf</p>
<p>Default configuration file. The file format and configuration options are described in <b>btrbk.conf</b>(5).</p> <h2>EXIT STATUS</h2>
<p><b>btrbk</b> returns the following error codes:</p>
<p>0</p>
<p>No problems occurred.</p>
<p>1</p>
<p>Generic error code.</p>
<p>2</p>
<p>Parse error: when parsing command-line options or configuration file.</p>
<p>3</p>
<p>Lockfile error: if lockfile is present on startup.</p>
<p>10</p>
<p>Backup abort: At least one backup task aborted.</p>
<p>255</p>
<p>Script error.</p> <h2>AVAILABILITY</h2>
<p>Please refer to the btrbk project page <b></b><b></b><i></i><b> &lt;https://digint.ch/btrbk/&gt;</b><i></i> <i>for further details.</i></p> <h2>SEE ALSO</h2>
<p><b>btrbk.conf</b>(5), <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8)</p>
<p>For more information about btrfs and incremental backups, see the web site at <i></i> &lt;https://btrfs.wiki.kernel.org/index.php/Incremental_Backup&gt;</p> <h2>AUTHOR</h2>
<p>Axel Burri <i></i> &lt;axel@tty0.ch&gt;</p>
