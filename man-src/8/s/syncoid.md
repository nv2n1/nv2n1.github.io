---
title: "syncoid(8)"
name: "syncoid"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syncoid/"
description: "syncoid – a tool to facilitates the asynchronous incremental replication of ZFS filesystems."
---

<p>syncoid – a tool to facilitates the asynchronous incremental replication of ZFS filesystems.</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>syncoid [options]... SOURCE TARGET or syncoid [options]... SOURCE [[USER]@]HOST:TARGET or syncoid [options]... [[USER]@]HOST:SOURCE TARGET or syncoid [options]... [[USER]@]HOST:SOURCE [[USER]@]HOST:TARGET</dd>
</dl>
<dl> 
<dt>SOURCE</dt> 
<dd>Source ZFS dataset. Can be either local or remote</dd> 
<dt>TARGET</dt> 
<dd>Target ZFS dataset. Can be either local or remote</dd>
<dd>Options:</dd></dl>
<dl> 
<dt><b>--compress</b>=<i>FORMAT</i></dt> 
<dd>Compresses data during transfer. Currently accepted options are gzip, pigz-fast, pigz-slow, zstd-fast, zstdmt-fast, zstd-slow, zstdmt-slow, lz4, xz, lzo (default) &amp; none</dd> 
<dt><b>--identifier</b>=<i>EXTRA</i></dt> 
<dd>Extra identifier which is included in the snapshot name. Can be used for replicating to multiple targets.</dd> 
<dt><b>--recursive</b>|r</dt> 
<dd>Also transfers child datasets</dd> 
<dt><b>--skip-parent</b></dt> 
<dd>Skips syncing of the parent dataset. Does nothing without '--recursive' option.</dd> 
<dt><b>--source-bwlimit=</b>&lt;limit k|m|g|t&gt;</dt> 
<dd>Bandwidth limit in bytes/kbytes/etc per second on the source transfer</dd> 
<dt><b>--target-bwlimit=</b>&lt;limit k|m|g|t&gt;</dt> 
<dd>Bandwidth limit in bytes/kbytes/etc per second on the target transfer</dd> 
<dt><b>--mbuffer-size</b>=<i>VALUE</i></dt> 
<dd>Specify the mbuffer size (default: 16M), please refer to <a href="/docs/linux/man/1-mbuffer/">mbuffer</a>(1) manual page.</dd> 
<dt><b>--pv-options</b>=<i>OPTIONS</i></dt> 
<dd>Configure how pv displays the progress bar, default '-p <b>-t</b> <b>-e</b> <b>-r</b> <b>-b</b>'</dd> 
<dt><b>--no-stream</b></dt> 
<dd>Replicates using newest snapshot instead of intermediates</dd> 
<dt><b>--no-sync-snap</b></dt> 
<dd>Does not create new snapshot, only transfers existing</dd> 
<dt><b>--keep-sync-snap</b></dt> 
<dd>Don't destroy created sync snapshots</dd> 
<dt><b>--create-bookmark</b></dt> 
<dd>Creates a zfs bookmark for the newest snapshot on the source after replication succeeds (only works with <b>--no-sync-snap</b>)</dd> 
<dt><b>--use-hold</b></dt> 
<dd>Adds a hold to the newest snapshot on the source and target after replication succeeds and removes the hold after the next successful replication. The hold name includes the identifier if set. This allows for separate holds in case of multiple targets</dd>
</dl>
<p><b>--preserve-recordsize</b> Preserves the recordsize on initial sends to the target</p>
<p><b>--preserve-properties</b> Preserves locally set dataset properties similar to the zfs send <b>-p</b> flag but this one will also work for encrypted datasets in non raw sends</p>
<dl> 
<dt><b>--no-rollback</b></dt> 
<dd>Does not rollback snapshots on target (it probably requires a readonly target)</dd>
</dl>
<p><b>--delete-target-snapshots</b> With this argument snapshots which are missing on the source will be destroyed on the target. Use this if you only want to handle snapshots on the source.</p>
<dl> 
<dt><b>--exclude</b>=<i>REGEX</i></dt> 
<dd>DEPRECATED. Equivalent to <b>--exclude-datasets</b>, but will be removed in a future release. Ignored if <b>--exclude-datasets</b> is also provided.</dd>
</dl>
<p><b>--exclude-datasets</b>=<i>REGEX</i> Exclude specific datasets which match the given regular expression. Can be specified multiple times</p>
<p><b>--exclude-snaps</b>=<i>REGEX</i> Exclude specific snapshots that match the given regular expression. Can be specified multiple times. If a snapshot matches both the exclude-snaps and include-snaps patterns, then it will be excluded.</p>
<p><b>--include-snaps</b>=<i>REGEX</i> Only include snapshots that match the given regular expression. Can be specified multiple times. If a snapshot matches both the exclude-snaps and include-snaps patterns, then it will be excluded.</p>
<p><b>--sendoptions</b>=<i>OPTIONS</i> Use advanced options for zfs send (the arguments are filtered as needed), e.g. syncoid <b>--sendoptions=</b>&quot;Lc e&quot; sets zfs send <b>-L</b> <b>-c</b> <b>-e</b> ...</p>
<p><b>--recvoptions</b>=<i>OPTIONS</i> Use advanced options for zfs receive (the arguments are filtered as needed), e.g. syncoid <b>--recvoptions=</b>&quot;ux recordsize o compression=lz4&quot; sets zfs receive <b>-u</b> <b>-x</b> recordsize <b>-o</b> compression=lz4 ...</p>
<dl> 
<dt><b>--sshconfig</b>=<i>FILE</i></dt> 
<dd>Specifies an <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) file to be used</dd> 
<dt><b>--sshkey</b>=<i>FILE</i></dt> 
<dd>Specifies a ssh key to use to connect</dd> 
<dt><b>--sshport</b>=<i>PORT</i></dt> 
<dd>Connects to remote on a particular port</dd> 
<dt><b>--sshcipher</b>|c=CIPHER</dt> 
<dd>Passes CIPHER to ssh to use a particular cipher set</dd> 
<dt><b>--sshoption</b>|o=OPTION</dt> 
<dd>Passes OPTION to ssh for remote usage. Can be specified multiple times</dd> 
<dt><b>--insecure-direct-connection</b>=<i>IP</i>:PORT[,IP:PORT]</dt> 
<dd>WARNING: DATA IS NOT ENCRYPTED. First address pair is for connecting to the target and the second for listening at the target</dd> 
<dt><b>--help</b></dt> 
<dd>Prints this helptext</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version number</dd> 
<dt><b>--debug</b></dt> 
<dd>Prints out a lot of additional information during a syncoid run</dd> 
<dt><b>--monitor-version</b></dt> 
<dd>Currently does nothing</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppresses non-error output</dd> 
<dt><b>--dumpsnaps</b></dt> 
<dd>Dumps a list of snapshots during the run</dd> 
<dt><b>--no-command-checks</b></dt> 
<dd>Do not check command existence before attempting transfer. Not recommended</dd> 
<dt><b>--no-resume</b></dt> 
<dd>Don't use the ZFS resume feature if available</dd> 
<dt><b>--no-clone-handling</b></dt> 
<dd>Don't try to recreate clones on target</dd> 
<dt><b>--no-privilege-elevation</b></dt> 
<dd>Bypass the root check, for use with ZFS permission delegation</dd> 
<dt><b>--force-delete</b></dt> 
<dd>Remove target datasets recursively, if there are no matching snapshots/bookmarks (also overwrites conflicting named snapshots)</dd>
</dl>
