---

title: "rdiff-backup(1)"
name: "rdiff-backup"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdiff-backup/"
description: "rdiff-backup – local/remote mirror and incremental backup"
---

<p>rdiff-backup – local/remote mirror and incremental backup</p> <h2>SYNOPSIS</h2>
<pre><code>rdiff-backup [options...] action
    [sub-options...] [locations...]
  
  rdiff-backup [--new]
    [-h|--help|-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p>rdiff-backup is a script, written in <b><a href="/docs/linux/man/1-python/">python</a></b>(1) that backs up one directory to another. The target directory ends up a copy (mirror) of the source directory, but extra reverse diffs are stored in a special sub-directory of that target directory, so you can still recover files lost some time ago. The idea is to combine the best features of a mirror and an incremental backup. rdiff-backup also preserves symlinks, special files, hardlinks, permissions, uid/gid ownership, and modification times.</p>
<p>rdiff-backup can also operate in a bandwidth efficient manner over a pipe, like <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). Thus you can use ssh and rdiff-backup to securely back a hard drive up to a remote location, and only the differences will be transmitted. Using the default settings, rdiff-backup requires that the remote system accept ssh connections, and that rdiff-backup is installed in the user’s PATH on the remote system. See the REMOTE OPERATION section for details.</p>
<p>Note that you should not write to the mirror directory except with rdiff-backup. Many of the increments are stored as reverse diffs, so if you delete or modify a file, you may lose the ability to restore previous versions of that file.</p>
<p>Finally, this man page is intended more as a precise description of the behavior and syntax of rdiff-backup. New users may want to check out the <b>examples</b> file included in the rdiff-backup distribution.</p>
<p>The rdiff-backup commands knows four types of parameters</p>

<p>1.generic options valid for all actions,</p>

<p>2.one action out of <b>backup</b>, <b>calculate</b>, <b>complete</b>, <b>compare</b>, <b>info</b>, <b>list</b>, <b>regress</b>, <b>remove</b>, <b>restore</b>, <b>server</b>, <b>test</b>, <b>verify</b>,</p>

<p>3.sub-options applicable to each action specifically, even though some are common to multiple actions,</p>

<p>4.zero, one, two or more location paths, either local or remote.</p>
<p>Note that this documents the <i>new</i> command line interface of rdiff-backup since 2.1+; for the traditional one, check <b>rdiff-backup-old(1)</b> but consider that it is deprecated and will disappear.</p> <h3>Generic options</h3>
<p>-h, --help</p>
<p>Prints brief usage information and exits. Add <b>--new</b> to be sure to get this CLI description, and not the old one. Placed <i>after</i> the action, outputs the action’s specific help message.</p>
<p>-V, --version</p>
<p>Prints the current version number and exits.</p>
<p>--api-version <i>apiversion</i></p>
<p>Sets the API version to the given integer between minimum and maximum versions as given by the <b>info</b> action. It is the responsibility of the user to make sure that this version is also supported by any server started by this client.</p>
<p>--chars-to-quote, --override-chars-to-quote <i>chars</i></p>
<p>If the filesystem to which we are backing up is not case-sensitive, automatic &quot;quoting&quot; of characters occurs. For example, a file 'Developer.doc' will be converted into ';068eveloper.doc'. To quote other characters or force quoting, e.g. in case rdiff-backup doesn’t recognize a case-insensitive file system, you need to specify this option. <i>chars</i> is a string of characters fit to be used in regexp square brackets (e.g. 'A-Z' as in '[A-Z]').</p>
<p><br/>
<b>Caution</b></p><p>do NOT change the chars to quote within the same repository! <br/> Actually, you only need to set this parameter when creating a new backup repository. Do also NOT quote any character used by rdiff-backup in <b>rdiff-backup-data</b> (any of 'a-z0-9._-')!</p>
 <p>--current-time <i>currenttime</i></p>
<p>This option is useful mainly for testing. If set, rdiff-backup will use it for the current time instead of consulting the clock. The argument is the number of seconds since the epoch.</p>
<p>--force</p>
<p>Authorize a more drastic modification of a directory than usual (for instance, when overwriting of a destination path, or when removing multiple sessions with <b>remove</b>). rdiff-backup will generally tell you if it needs this.</p>
<p><br/>
<b>Caution</b></p><p>You can cause data loss if you mis-use this option. <br/> Furthermore, do NOT use this option when doing a restore, as it will DELETE files, unless you absolutely know what you are doing.</p>
 <p>--fsync, --no-fsync</p>
<p>This will enable/disable issuing fsync from rdiff-backup altogether. This option is designed to optimize performance on busy backup systems.</p>
<p><br/>
<b>Caution</b></p><p>This may render your backup unusable in case of filesystem failure. <br/> Default is hence for fsync to be enabled.</p>
 <p>--new, --no-new</p>
<p>enforce (or not) the usage of the new parameters. The default currently is to show the old usage, but this will change in the near future.</p>
<p>--null-separator</p>
<p>Use nulls (\0) instead of newlines (\n) as line separators, which may help when dealing with filenames containing newlines. This affects the expected format of the files specified by the <b>--{include|exclude}-filelist[-stdin]</b> switches as well as the format of the files statistics.</p>
<p>--parsable-output</p>
<p>If set, rdiff-backup’s output will be tailored for easy parsing by computers, instead of convenience for humans. Currently this only applies when listing increments using the <b>list increments</b> action, where the time will be given in seconds since the epoch.</p>
<p>--remote-schema <i>remoteschema</i></p>
<p>Specify an alternate method of connecting to a remote computer. This is necessary to get rdiff-backup not to use ssh for remote backups, or if, for instance, rdiff-backup is not in the PATH on the remote side. See the REMOTE OPERATION section for details.</p>
<p>--remote-tempdir <i>dirpath</i></p>
<p>use path as temporary directory on the remote side of the connection. If set explicitly, remember that &quot;no space left&quot; error messages <i>might</i> apply to this directory.</p>
<p>--ssh-compression, --no-ssh-compression</p>
<p>use SSH with or without compression with default remote-schema. This option is ignored when using <b>--remote-schema</b>. Compression is on by default.</p>
<p>--tempdir <i>dirpath</i></p>
<p>Sets the directory that rdiff-backup uses for temporary files to the given path. The environment variables TMPDIR, TEMP, and TMP can also be used to set the temporary files directory. See the documentation of the Python tempfile module for more information. If set explicitly, remember that &quot;no space left&quot; error messages <i>might</i> apply to this directory.</p>
<p>--terminal-verbosity {<b>0</b>,<b>1</b>,<b>2</b>,<b>3</b>,<b>4</b>,<b>5</b>,<b>6</b>,<b>7</b>,<b>8</b>,<b>9</b>}</p>
<p>select which verbosity to use for messages on the terminal, the default is given by <b>--verbosity</b>.</p>
<p>--use-compatible-timestamps</p>
<p>Create timestamps in which the hour/minute/second separator is a - (hyphen) instead of a : (colon). It is safe to use this option on one backup, and then not use it on another; rdiff-backup supports the intermingling of different timestamp formats. This option is enabled by default on platforms which require that the colon be escaped.</p>
<p>-v, --verbosity {<b>0</b>,<b>1</b>,<b>2</b>,<b>3</b>,<b>4</b>,<b>5</b>,<b>6</b>,<b>7</b>,<b>8</b>,<b>9</b>}</p>
<p>Specify verbosity level (0 is totally silent, 3 is the default, and 9 is noisiest). This determines how much is written to the log file, and without using <b>--terminal-verbosity</b> to the terminal..</p> <h3>Actions</h3>
<p>backup [CREATION OPTIONS] [COMPRESSION OPTIONS] [SELECTION OPTIONS] [FILESYSTEM OPTIONS] [USER GROUP OPTIONS] [STATISTICS OPTIONS] <i>sourcedir</i> <i>targetdir</i></p>
<p>back-up a source directory to a target backup repository.</p>
<p>calculate [--method <b>average</b>] <i>statfile1</i> <i>statfile2</i> [...]</p>
<p>calculate average across multiple statistics files</p><p>--method <b>average</b></p>
<p>there is currently only one method and it is the default, but it might change in the future.</p> <p>complete [--cword <i>index</i>] [--unique|--no-unique] <b>--</b> <i>words</i> [...]</p>
<p>outputs a list of fitting options given already entered parameters. This option is of no relevance to backup tasks, it is only to be used to support programmatic completion like in bash. See the documentation for more details if you plan to write your own completion code, e.g. for an alternative shell.</p><p>--cword <i>index</i></p>
<p>index where the cursor currently is within the list of words.</p>
<p>--unique,--no-unique</p>
<p>should parameters already entered by the user be offered again, or not?</p> <p>compare [SELECTION OPTIONS] [--method <i>method</i>] [--at <i>time</i>] <i>sourcedir</i> <i>targetdir</i></p>
<p>Compare a directory with the backup set at the given time. This can be useful to see how archived data differs from current data, or to check that a backup is current.</p><p>--method <i>method</i></p>
<p>method used to compare can be either <b>meta</b>, <b>full</b> or <b>hash</b>, where the default is <b>meta</b>, which is also how rdiff-backup decides which file needs to be backed-up. Note that with <b>full</b>, the repository data will be copied in its entirety to the source side and compared byte by byte. This is the slowest but most complete compare method. With <b>hash</b> only the SHA1 checksum of regular files will be compared. With <b>meta</b> only the metadata of files will be compared (name, size, date, type, etc).</p>
<p>--at <i>time</i></p>
<p>at which <i>time</i> of the back-up directory should the comparaison take place. The default is <b>now</b>, meaning the latest version. See TIME FORMATS for details.</p> <p>info</p>
<p>outputs information about the current system in YAML format, so that it can be used in a bug report, and exits.</p>
<p>list <b>files</b> [<b>--changed-since</b> <i>time</i>|<b>--at</b> <i>time</i>] <i>repository</i></p>
<p>list modified or existing files in a given back-up repository.</p><p>--changed-since <i>time</i></p>
<p>List the files that have changed in the destination directory since the given time. See TIME FORMATS for the format of time. If a directory in the archive is specified, list only the files under that directory. This option does not read the source directory; it is used to compare the contents of two different rdiff-backup sessions. See TIME FORMATS for details.</p>
<p>--at <i>time</i></p>
<p>List the files in the archive that were present at the given time. If a directory in the archive is specified, list only the files under that directory. See TIME FORMATS for details.</p> <p>list <b>increments</b> [<b>--no-size</b>|<b>--size</b>] <i>repository</i></p>
<p>list increments with date in a given back-up repository.</p><p>--no-size,--size</p>
<p>Show or not the size of each increment in the repository. The default is to <i>not</i> show sizes. When showing sizes, it becomes allowable to specify a directory within a repository, then only the cumulated sizes of that directory will be shown.</p> <p>regress [COMPRESSION OPTIONS] [USER GROUP OPTIONS] [TIMESTAMP OPTIONS] <i>repository</i></p>
<p>If an rdiff-backup session fails, this action will undo the failed directory. This happens automatically if you attempt to back-up to a directory and the last backup failed. You can use the <b>--force</b> option to undo the last backup even if it wasn’t failed (starting with API 201, use <b>--api-version</b> if necessary).</p>
<p>remove <b>increments</b> <b>--older-than</b> <i>time</i> [<b>--size</b>] <i>repository</i></p>
<p>Remove the incremental backup information in the destination directory that has been around longer than the given time, or the oldest one if no time is provided.</p><p>By default, rdiff-backup will only delete information from one session at a time. To remove two or more sessions at the same time, supply the <b>--force</b> option (rdiff-backup will tell you if it is required).</p>
<p>Note that snapshots of deleted files are covered by this operation. Thus if you deleted a file two weeks ago, backed up immediately afterwards, and then ran rdiff-backup with 'remove increments --older-than 10D' today, no trace of that file would remain.</p>
<p>--older-than <i>time</i></p>
<p>all the increments older than the given time will be deleted. See TIME FORMATS for details.</p>
<p>--size</p>
<p>Show the size of each increment being removed. The default is to <i>not</i> show sizes.</p> <p>restore [CREATION OPTIONS] [COMPRESSION OPTIONS] [SELECTION OPTIONS] [FILESYSTEM OPTIONS] [USER GROUP OPTIONS] [<b>--at</b> <i>time</i>|<b>--increment</b>] <i>source</i> <i>targetdir</i></p>
<p>restore a source backup repository at a specific time or a specific source increment to a target directory. See RESTORING for details.</p><p>--at <i>time</i></p>
<p>the <i>source</i> parameter is interpreted as a back-up directory, and the content is restored from the given time. See TIME FORMATS for details.</p>
<p>--increment</p>
<p>the <i>source</i> parameter is expected to be an increment within a back-up repository, to be restored into the given target directory.</p> <p>server [RESTRICT OPTIONS] [<b>--debug</b>]</p>
<p>Enter server mode (not to be invoked directly, but instead used by another rdiff-backup process on a remote computer).</p><p>--debug</p>
<p>Start the server in debug mode so that it stops on an early breakpoint and can be remotely debugged using <i>rpdb</i> &lt;https://github.com/tamentis/rpdb&gt;. See the <i>developer’s documentation</i> &lt;https://github.com/rdiff-backup/rdiff-backup/blob/master/docs/DEVELOP.adoc#debug-client-server-mode&gt; for details.</p> <p>test <i>remote_location_1</i> [<i>remote_location_2</i> ...]</p>
<p>Test for the presence of a compatible rdiff-backup server as specified in the remote location argument(s) (of which the filename section will be checked for existence). See the REMOTE OPERATION section for details.</p>
<p>verify [<b>--at</b> <i>time</i>] <i>location</i></p>
<p>Check all the data in the repository at the given time by computing the SHA1 hash of all the regular files and comparing them with the hashes stored in the metadata file.</p><p>--at <i>time</i></p>
<p>the time of the data which needs to be verified. See TIME FORMATS for details.</p> <h2>COMPRESSION OPTIONS</h2>
<p>--compression, --no-compression</p>
<p>Enable or disable the default gzip compression of most of the .snapshot and .diff increment files stored in the <b>rdiff-backup-data</b> directory. A backup volume can contain compressed and uncompressed increments, so using this option inconsistently is fine. Default is to compress all files, except those excluded as noted below.</p>
<p>--not-compressed-regexp <i>regexp</i></p>
<p>Do not compress increments based on files whose filenames match regexp. The default includes many common audiovisual and archive files, and may be found from the help.</p> <h2>CREATION OPTIONS</h2>
<p>--create-full-path</p>
<p>Normally only the final directory of the destination path will be created if it does not exist. With this option, all missing directories on the destination path will be created. Use this option with care: if there is a typo in the remote path, the remote filesystem could fill up very quickly (by creating a duplicate backup tree). For this reason this option is primarily aimed at scripts which automate backups.</p> <h2>FILESYSTEM OPTIONS</h2>
<p>--acls, --no-acls</p>
<p>enable/disable back-up of Access Control Lists.</p>
<p>--carbonfile, --no-carbonfile</p>
<p>enable/disable back-up of carbon files (MacOS X).</p>
<p>--eas, --no-eas</p>
<p>enable/disable back-up of Extended Attributes.</p>
<p>--resource-forks, --no-resource-forks</p>
<p>enable/disable back-up of resource forks (MacOS X).</p>
<p>--hard-links, --no-hard-links</p>
<p>do (or not) keep hard-link relationships between files. Disabling hard-links generally increases the disk space usage but decreases memory usage. Hard-links are disabled by default if the backup source or restore destination is running on native Windows.</p>
<p>--compare-inode, --no-compare-inode</p>
<p>This option prevents rdiff-backup from flagging a hardlinked file as changed when its device number and/or inode changes. This option is useful in situations where the source filesystem lacks persistent device and/or inode numbering. For example, network filesystems may have mount-to-mount differences in their device number (but possibly stable inode numbers); USB/1394 devices may come up at different device numbers each remount (but would generally have same inode number); and there are filesystems which don’t even have the same inode numbers from use to use. Without the option rdiff-backup may generate unnecessary numbers of tiny diff files.</p>
<p>--never-drop-acls</p>
<p>Exit with error instead of dropping ACLs or ACL entries. Normally this may happen (with a warning) because the destination does not support them or because the relevant user/group names do not exist on the destination side.</p> <h2>RESTRICT OPTIONS</h2>
<p>--restrict-path <i>dirpath</i></p>
<p>Require that all file access be inside the given path. This switch, and <b>--restrict-mode</b>, are intended to be used with the <b>server</b> action to provide a bit more protection when doing automated remote backups.</p>
<p><br/>
<b>Caution</b></p><p>Those options are <i>not</i> intended as your only line of defense so please don’t do something silly like allow public access to an rdiff-backup server run with <b>--restrict-mode read-only</b>.</p>
 <p>--restrict-mode {<b>read-write</b>,<b>read-only</b>,<b>update-only</b>}</p>
<p>restriction mode for the directory given by <b>--restrict-path</b>, either full access (aka read-write), read-only, or only to update incrementally an already existing back-up (default is <b>read-write</b>).</p> <h2>SELECTION OPTIONS</h2>
<p>This section only quickly lists the existing options, the section FILE SELECTION explains those more in details.</p> <h3>Globs, Regex, File lists selection</h3>
<p>--include,--exclude <i>glob</i></p>
<p>Include/exclude the file or files matched by <i>glob</i> (also known as shell pattern). If a directory is excluded, then files under that directory will also be excluded.</p>
<p>--include-globbing-filelist,--exclude-globbing-filelist <i>globsfile</i></p>
<p>Include/exclude according to the listed globs, similar to <b>--include</b> or <b>--exclude</b>.</p>
<p>--include-globbing-filelist-stdin,--exclude-globbing-filelist-stdin</p>
<p>Like the previous option but the list of globs is coming from standard input.</p>
<p>--include-regexp,--exclude-regexp <i>regexp</i></p>
<p>Include/exclude files matching the given regexp (according to Python rules).</p>
<p>--include-filelist,--exclude-filelist <i>listfile</i></p>
<p>Include/exclude the files listed in <i>filelist</i>. This is a best fit for an automatically generated list of files, else use globbing.</p>
<p>--include-filelist-stdin,--exclude-filelist-stdin</p>
<p>Like the previous but the filelist is coming from standard input.</p> <h3>Special files selection</h3>
<p><br/>
<b>Note</b></p><p>All special files are included by default, so that including them explicitly isn’t generally required. <br/> Exceptions are described.</p>
 <p>--include-device-files,--exclude-device-files</p>
<p>Include/exclude all device files. This can be useful for security/permissions reasons or if rdiff-backup is not handling device files correctly.</p>
<p>--include-fifos,--exclude-fifos</p>
<p>Include/exclude all fifo files.</p>
<p>--include-sockets,--exclude-sockets</p>
<p>Include/exclude all socket files.</p>
<p>--include-symbolic-links,--exclude-symbolic-links</p>
<p>Include/exclude all symbolic links. Contrary to the general rule, symlinks are excluded by default under Windows so that NTFS reparse points aren’t backed-up.</p>
<p>--include-special-files,--exclude-special-files</p>
<p>Include/exclude all the special files listed above.</p> <h3>Other selections</h3>
<p>--include-other-filesystems,--exclude-other-filesystems</p>
<p>Include/exclude files on file systems (identified by device number) other than the file system the root of the source directory is on. The default is to include other filesystems.</p>
<p>--include-if-present,--exclude-if-present <i>filename</i></p>
<p>Include/exclude directories if they contain the given <i>filename</i>. Files directly in an included directory are also considered included. This doesn’t apply recursively though so that the <i>filename</i> must be present in <i>all</i> directories of a hierarchy for it to be fully included.</p>
<p>--max-file-size <i>sizeinbytes</i></p>
<p>Exclude files that are larger than the given size in bytes.</p>
<p>--min-file-size <i>sizeinbytes</i></p>
<p>Exclude files that are smaller than the given size in bytes.</p> <h2>STATISTICS OPTIONS</h2>
<p>--file-statistics, --no-file-statistics</p>
<p>Enable/disable writing to the 'file_statistics' file in the <b>rdiff-backup-data</b> directory. rdiff-backup will run slightly quicker and take up a bit less space. Default is to write the statistics file(s).</p><p>See the FILES section for more information about statistics files.</p> <p>--no-print-statistics, --print-statistics</p>
<p>Summary statistics will be printed (or not) after a successful backup. Even if disabled (the default), this information will still be available from the session statistics file.</p> <h2>TIMESTAMP OPTIONS</h2>
<p>--allow-duplicate-timestamps</p>
<p>This option is only to be used if you encounter the issue of metadata mirrors with the same timestamp. In such cases, you may use this flag to first recover from the failed backup with something like</p> <pre>rdiff-backup regress --allow-duplicate-timestamps {targetdir}</pre> <p>after which you will need to remove those old duplicate entries using the <b>remove increments</b> action.</p> <h2>USER GROUP OPTIONS</h2>
<p>See the USERS AND GROUPS section for more information.</p>
<p>--group-mapping-file <i>mapfile</i></p>
<p>Map group names and IDs according to the group mapping file <i>mapfile</i>.</p>
<p>--user-mapping-file <i>mapfile</i></p>
<p>Map user names and IDs according to the user mapping file <i>mapfile</i>.</p>
<p>--preserve-numerical-ids</p>
<p>If set, rdiff-backup will preserve uids/gids instead of trying to preserve unames and gnames.</p> <h2>RESTORING</h2>
<p>There are two ways to tell rdiff-backup to restore a file or directory:</p>

<p>1.you can run rdiff-backup <b>restore</b> on a mirror file and define a time from which to restore (by default the latest one).</p>

<p>2.you can run the <b>restore</b> action on an increment file with the sub-option <b>--increment</b>.</p>
<p>For example, suppose in the past you have run:</p>
 <pre>rdiff-backup backup /usr /usr.backup</pre> <p>to back up the '/usr' directory into the '/usr.backup' directory, and now want a copy of the '/usr/local' directory the way it was 3 days ago placed at '/usr/local.old'.</p>
<p>One way to do this is to run:</p>
 <pre>rdiff-backup restore --at 3D /usr.backup/local /usr/local.old</pre> <p>here above the '3D' means 3 days (for other ways to specify the time, see the TIME FORMATS section). The '/usr.backup/local' directory was selected, because that is the directory containing the current version of 'usr/local'.</p>
<p>Note that the parameter of <b>--at</b> always specifies an exact time. (So '3D' refers to the moment 72 hours before the present). If there was no backup made at that time, rdiff-backup restores the state recorded for the previous backup. For instance, in the above case, if '3D' is used, and there are only backups from 2 days and 4 days ago, '/usr/local' as it was 4 days ago will be restored.</p>
<p>The second way to restore files involves finding the corresponding increment file. It would be in the '/backup/rdiff-backup-data/increments/usr' directory, and its name would be something like 'local.2002-11-09T12:43:53-04:00.dir' where the time indicates it is from 3 days ago. Note that the increment files all end in '.diff', '.snapshot', '.dir', or '.missing', where '.missing' just means that the file didn’t exist at that time (finally, some of these may be gzip-compressed, and have an extra '.gz' to indicate this). Then running:</p>
 <pre>rdiff-backup restore --increment \
    /backup/rdiff-backup-data/increments/usr/local.{time}.dir \
    /usr/local.old</pre> <p>would also restore the file as desired.</p>
<p>If you are not sure exactly which version of a file you need, it is probably easiest to either restore from the increments files as described immediately above, or to see which increments are available with 'list increments', and then specify an exact time with <b>--at</b>.</p> <h2>TIME FORMATS</h2>
<p>rdiff-backup uses time strings in two places.</p>
<p>Firstly, all of the increment files rdiff-backup creates will have the time in their filenames in the w3 datetime format as described in a w3 note at <i></i> &lt;https://www.w3.org/TR/NOTE-datetime&gt;. Basically they look like '2001-07-15T04:09:38-07:00', which is basically &quot;{Year}-{Month}-{Day}T{Hours}:{Minutes}:{Seconds}{Timezone}&quot;, the time zone being 7 hours <i>behind</i> UTC in this example (hence the minus).</p>
<p>Secondly, the <b>--at</b>, <b>--changed-since</b>, <b>--older-than</b> options take a time string, which can be given in any of several formats:</p>

<p>1.the string 'now' (refers to the current time)</p>

<p>2.a sequences of digits, like '123456890' (indicating the time in seconds after the epoch)</p>

<p>3.A string like '2002-01-25T07:00:00+02:00' in datetime format</p>

<p>4.An interval, which is a number followed by one of the characters s, m, h, D, W, M, or Y (indicating seconds, minutes, hours, days, weeks, months, or years respectively), or a series of such pairs. In this case the string refers to the time that preceded the current time by the length of the interval. For instance, '1h78m&quot;' indicates the time that was one hour and 78 minutes ago. The calendar here is unsophisticated: a month is always 30 days, a year is always 365 days, and a day is always 86400 seconds.</p>

<p>5.A date format of the form &quot;YYYY/MM/DD&quot;, &quot;YYYY-MM-DD&quot;, &quot;MM/DD/YYYY&quot;, or &quot;MM-DD-YYYY&quot;, which indicates midnight on the day in question, relative to the current timezone settings. For instance, '2002/3/5', '03-05-2002', and '2002-3-05' all mean March 5th, 2002 (needless to say that starting with the year is less confusing for non-Americans).</p>

<p>6.A backup session specification which is a non-negative integer followed by 'B'. For instance, '0B' specifies the time of the current mirror, and '3B' specifies the time of the 3rd newest increment.</p> <h2>REMOTE OPERATION</h2>
<p>In order to access remote files, rdiff-backup opens up a pipe to a copy of rdiff-backup running on the remote machine. Thus rdiff-backup must be installed on both ends. To open this pipe, rdiff-backup first splits the location into 'host_info::pathname'. It then substitutes 'host_info' into the remote schema, and runs the resulting command, reading its input and output.</p>
<p>The 'host_info' can be anything understood as a destination by your version of SSH. Assuming it is the standard OpenSSH, it can be:</p>

<p>•either '[user@]hostname'</p>

<p>•or a URI of the form 'ssh://[user@]hostname[:port]'.</p>
<p>The default remote schema is 'ssh -C {h} rdiff-backup --server' where 'host_info' is substituted for '{h}'. So if the 'host_info' is 'user@host.net', then rdiff-backup runs 'ssh <i></i> &lt;user@host.net&gt; rdiff-backup --server<i>'.</i> <i>Using </i><b>--remote-schema</b><i>, rdiff-backup can invoke an arbitrary command in order to open up a remote pipe.</i> <i>For instance,</i></p>
 <pre>rdiff-backup --remote-schema 'cd /usr; {h}' backup \
                    foo 'rdiff-backup server'::bar</pre> <p>is basically equivalent to (but slower than)</p>
 <pre>rdiff-backup backup foo /usr/bar</pre> <p>Concerning quoting, if for some reason you need to put two consecutive colons in the 'host_info' section of a 'host_info::pathname' argument, or in the pathname of a local file, you can quote one of them by prepending a backslash. So in 'a\::b::c', 'host_info' is 'a::b' and the pathname is 'c'. Similarly, if you want to refer to a local file whose filename contains two consecutive colons, like 'strange::file', you’ll have to quote one of the colons as in 'strange\::file'. Because the backslash is a quote character in these circumstances, it too must be quoted to get a literal backslash, so 'foo\::\\bar' evaluates to 'foo::\bar'. To make things more complicated, because the backslash is also a common shell quoting character, you may need to type in '\\\\' at the shell prompt to get a literal backslash.</p>
<p>You may also use the placehoders '{Vx}', '{Vy}' and '{Vz}' for the 'x.y.z' version of rdiff-backup, so that you can have multiple versions of rdiff-backup installed on the server, and automatically targeted from the client.</p>
<p>For example, if you have rdiff-backup 2.1.5 and 2.2.1 installed in virtual environments on the server, respectively under '/usr/local/lib/rdiff-backup-2.0' and '/usr/local/lib/rdiff-backup-2.1' (we assume that the z-Version isn’t relevant to any kind of compatibility), then the client may be called with the following remote schema:</p>
 <pre>ssh -C {h} /usr/local/lib/rdiff-backup-{Vx}.{Vy} --server</pre> <p>The client will then use the correct version of rdiff-backup based on its own version 'x.y.z'. You’ll find more explanations in the <b>migration</b> file in the documentation.</p>
<p>If you need to include a literal '%' in the string specified by <b>--remote-schema</b>, quote it with another '%', as in '%%' (this is due to the compatibility with the deprecated host placeholder '%s', which you shouldn’t use anymore).</p>
<p>And finally, if you need to include literal '{ }' (curly braces) in the the string specified by <b>--remote-schema</b>, quote them (both) by doubling each of them up, as in '{{ foo=0; }}'.</p>
<p>Although ssh itself may be secure, using rdiff-backup in the default way presents some security risks. For instance if the server is run as root, then an attacker who compromised the client could then use rdiff-backup to overwrite arbitrary server files by &quot;backing up&quot; over them. Such a setup can be made more secure by using the sshd configuration option 'command=&quot;rdiff-backup server&quot;' possibly along with the <b>--restrict-path</b> and <b>--restrict-mode</b> options to rdiff-backup. For more information, see the web page, the wiki, and the entries for those options on this man page.</p> <h2>FILE SELECTION</h2>
<p>rdiff-backup has a number of file selection options. When rdiff-backup is run, it searches through the given source directory and backs up all the files matching the specified options. This selection system may appear complicated, but it is supposed to be flexible and easy-to-use. If you just want to learn the basics, first look at the selection examples in the <b>examples</b> file included in the package, or on the web at <i></i> &lt;https://rdiff-backup.net/examples.html&gt;.</p>
<p>rdiff-backup’s selection system was originally inspired by <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), but there are many differences. For instance, trailing backslashes have no special significance.</p>

<p><br/>
<b>Important</b></p><p>include and exclude patterns under Windows solely support slashes '/' as file separators, given that backslashes '\' have a special meaning in regex/glob patterns.</p>
 <p>All the available file selection conditions are listed under SELECTION OPTIONS.</p>
<p>Two principles need to be understood before really starting:</p>

<p>1.pattern matching is stupid about paths, it just does pattern matching and can’t interpret patterns like path, especially it can’t resolve absolute into relative paths and vice-versa (compare with the '-path' option of find).</p>

<p>2.pattern matching is done on the complete path of each found file (no partial matching and no file name matching). Beware that complete path does <i>not</i> mean full path, it can be a complete relative path.</p>
<p>For example, the pattern 'bar' matches the path 'bar', but doesn’t match the path 'foo/bar' and neither the path './bar'. Both are matched by the pattern '*/bar', as well as by '**/bar'. This last pattern would match any path containing the file 'bar', e.g. 'foo/boz/bar'.</p>
<p>Each file selection condition either matches or doesn’t match a given file. A given file is excluded by the file selection system exactly when the first matching file selection condition specifies that the file be excluded; otherwise the file is included. When backing up, if a file is excluded, rdiff-backup acts as if that file does not exist in the source directory. When restoring, an excluded file is considered not to exist in either the source or target directories.</p>
<p>For instance,</p>
 <pre>rdiff-backup backup --include /usr \
                    --exclude /usr /usr /backup</pre> <p>is exactly the same as</p>
 <pre>rdiff-backup backup /usr /backup</pre> <p>because the include and exclude directives match exactly the same files, and the <b>--include</b> comes first, giving it precedence. Similarly,</p>
 <pre>rdiff-backup backup --include /usr/local/bin \
                    --exclude /usr/local /usr /backup</pre> <p>would backup the '/usr/local/bin' directory (and its contents), but not '/usr/local/doc'.</p>
<p>The include, exclude, include-globbing-filelist, and exclude-globbing-filelist options accept extended shell globbing patterns. These patterns can contain the special patterns '*', '**', '?', and '[...]'. As in a normal shell, '*' can be expanded to any string of characters not containing '/', '?' expands to any character except '/', and '[...]' expands to a single character of those characters specified (ranges are acceptable). The new special pattern, '**', expands to any string of characters whether or not it contains '/'. Furthermore, if the pattern starts with 'ignorecase:' (case insensitive), then this prefix will be removed and any character in the string can be replaced with an upper or lowercase version of itself.</p>
<p>If you need to match filenames which contain the above globbing characters, they may be escaped using a backslash '\'. The backslash will only escape the character following it so for '**' you will need to use '\*\*' to avoid escaping it to the '*' globbing character.</p>
<p>Remember that you may need to quote these characters when typing them into a shell, so the shell does not interpret the globbing patterns before rdiff-backup sees them.</p>
<p>The <b>--exclude</b> <i>pattern</i> option matches a file if and only if:</p>

<p>1.pattern can be expanded into the file’s filename, or</p>

<p>2.the file is inside a directory matched by the option.</p>
<p>Conversely, <b>--include</b> <i>pattern</i> matches a file if and only if:</p>

<p>1.pattern can be expanded into the file’s filename,</p>

<p>2.the file is inside a directory matched by the option, or</p>

<p>3.the file is a directory which contains a file matched by the option.</p>
<p>For example,</p>
 <pre>--exclude /usr/local</pre> <p>matches '/usr/local', '/usr/local/lib', and '/usr/local/lib/netscape'. It is the same as</p>
 <pre>--exclude /usr/local --exclude '/usr/local/**'</pre> <p>And similarly:</p>
 <pre>--include /usr/local</pre> <p>specifies that '/usr', '/usr/local', '/usr/local/lib', and '/usr/local/lib/netscape' (but not '/usr/doc') all be backed up. Thus you don’t have to worry about including parent directories to make sure that included subdirectories have somewhere to go. Finally,</p>
 <pre>--include ignorecase:'/usr/[a-z0-9]foo/*/**.py'</pre> <p>would match a file like '/usr/5fOO/hello/there/world.py'. If it did match anything, it would also match '/usr'. If there is no existing file that the given pattern can be expanded into, the option will not match '/usr'.</p>
<p>The <b>--include-filelist</b>, <b>--exclude-filelist</b>, <b>--include-filelist-stdin</b>, and <b>--exclude-filelist-stdin</b> options also introduce file selection conditions. They direct rdiff-backup to read in a file, each line of which is a file specification, and to include or exclude the matching files. Lines are separated by newlines or nulls, depending on whether the <b>--null-separator</b> switch was given. Each line in a filelist is interpreted similarly to the way extended shell patterns are, with a few exceptions:</p>

<p>1.Globbing patterns like '*', '**', '?', and '[...]' are not expanded.</p>

<p>2.Include patterns do not match files in a directory that is included. So '/usr/local' in an include file will not match '/usr/local/doc'.</p>

<p>3.Lines starting with '+ [...]' (plus followed by a space) are interpreted as include directives, even if found in a filelist referenced by <b>--exclude-filelist</b>. Similarly, lines starting with '- [...]' (minus followed by a space) exclude files even if they are found within an include filelist.</p>
<p>For example, if the file 'list.txt' contains the lines:</p>
 <pre>/usr/local
- /usr/local/doc
/usr/local/bin
+ /var
- /var</pre> <p>then '--include-filelist list.txt' would include '/usr', '/usr/local', and '/usr/local/bin'. It would exclude '/usr/local/doc', '/usr/local/doc/python', etc. It neither excludes nor includes '/usr/local/man', leaving the fate of this directory to the next specification condition. Finally, it is undefined what happens with '/var'. A single file list should not contain conflicting file specifications.</p>
<p>The <b>--include-globbing-filelist</b> and <b>--exclude-globbing-filelist</b> options also specify filelists, but each line in the filelist will be interpreted as a globbing pattern the way <b>--include</b> and <b>--exclude</b> options are interpreted (although '+ ' and '- ' prefixing is still allowed). For instance, if the file 'globbing-list.txt' contains the lines:</p>
 <pre>dir/foo</pre> <p>Then '--include-globbing-filelist globbing-list.txt' would be exactly the same as specifying on the command line:</p>
 <pre>--include dir/foo --include dir/bar --exclude **</pre> <p>Finally, the <b>--include-regexp</b> and <b>--exclude-regexp</b> allow files to be included and excluded if their filenames match a python regular expression. Regular expression syntax is too complicated to explain here, but is covered in Python’s library reference. Unlike the <b>--include</b> and <b>--exclude</b> options, the regular expression options don’t match files containing or contained in matched files. So for instance</p>
 <pre>--include '[0-9]{7}(?!foo)'</pre> <p>matches any files whose full pathnames contain 7 consecutive digits which aren’t followed by 'foo'. However, it wouldn’t match '/home' even if '/home/ben/1234567' existed.</p> <h2>USERS AND GROUPS</h2>
<p>There can be complications preserving ownership across systems. For instance the username that owns a file on the source system may not exist on the destination. Here is how rdiff-backup maps ownership on the source to the destination (or vice-versa, in the case of restoring):</p>

<p>1.If the <b>--preserve-numerical-ids</b> option is given, the remote files will always have the same uid and gid, both for ownership and ACL entries. This may cause unames and gnames to change.</p>

<p>2.Otherwise, attempt to preserve the user and group names for ownership and in ACLs. This may result in files having different uids and gids across systems.</p>

<p>3.If a name cannot be preserved (e.g. because the username does not exist), preserve the original id, but only in cases of user and group ownership. For ACLs, omit any entry that has a bad user or group name.</p>

<p>4.The <b>--user-mapping-file</b> and <b>--group-mapping-file</b> options override this behavior. If either of these options is given, the policy described in 2 and 3 above will be followed, but with the mapped user and group instead of the original. If you specify both <b>--preserve-numerical-ids</b> and one of the mapping options, the behavior is undefined.</p>
<p>The user and group mapping files both have the same format:</p>
 <pre>old_name_or_id1:new_name_or_id1
old_name_or_id2:new_name_or_id2
[...etc...]</pre> <p>Each line should contain a name or id, followed by a colon ':', followed by another name or id. If a name or id is not listed, they are treated in the default way described above.</p>
<p>When restoring, the above behavior is also followed, but note that the original source user/group information will be the input, not the already mapped user/group information present in the backup repository. For instance, suppose you have mapped all the files owned by alice in the source so that they are owned by ben in the repository, and now you want to restore, making sure the files owned originally by alice are still owned by alice. In this case there is no need to use any of the mapping options. However, if you wanted to restore the files so that the files originally owned by alice on the source are now owned by ben, you would have to use the mapping options, even though you just want the unames of the repository’s files preserved in the restored files.</p>
<p>See USER GROUP OPTIONS for a list and description of related options.</p> <h2>FILES</h2>
<p><i>any-config-file</i></p>
<p>you can create a file with one option/action/sub-option per line and use it on the command line with an at sign prefix like <i>@any-config-file</i> and its content will be interpreted as if given on the command line.</p><p>For example, creating a file 'mybackup' with following content:</p>
 <pre>--verbosity
5
backup
source_dir
target_dir</pre> <p>and calling 'rdiff-backup @mybackup' will be the same as calling 'rdiff-backup --verbosity 5 backup source_dir target_dir'.</p> <p><b>session_statistics</b>, <b>file_statistics</b></p>
<p>Every session rdiff-backup saves various statistics into two files, the session statistics file at 'rdiff-backup-data/session_statistics.{datetime}.data' and the files statistics at 'rdiff-backup-data/directory_statistics.{datetime}.data'. They are both text files and contain similar information: how many files changed, how many were deleted, the total size of increment files created, etc. However, the session statistics file is intended to be very readable and only describes the session as a whole. The files statistics file is more compact (and slightly less readable) but describes every directory backed up. It also may be compressed to save space.</p><p>See also STATISTICS OPTIONS and the <b>--null-separator</b> option.</p> <p><b>backup.log</b>, <b>restore.log</b>, <b>error_log</b></p>
<p>rdiff-backup will save various messages to the log file, which is 'rdiff-backup-data/backup.log' for backup sessions and 'rdiff-backup-data/restore.log' for restore sessions. Generally what is written to this file will coincide with the messages displayed to stdout or stderr, although this can be changed with the <b>--terminal-verbosity</b> option.</p><p>Errors during backup are also written to a file 'rdiff-backup-data/error_log.{datetime}.data'.</p>
<p>The log files are not compressed and can become quite large if rdiff-backup is run with high verbosity.</p> <h2>ENVIRONMENT</h2>
<p>RDIFF_BACKUP_VERBOSITY=<i>[0-9]</i></p>
<p>the default verbosity for log file and terminal, can be overwritten by the corresponding options <b>-v/--verbosity</b> and <b>--terminal-verbosity</b>.</p>
<p>RDIFF_BACKUP_DEBUG=[<i>address</i>][:<i>port</i>]</p>
<p>set a non-default listening address and/or port (default is 127.0.0.1:4444) for rpdb. Valid values are <i>address</i>, <i>address:port</i> or <i>:port</i>.</p>
<p>RDIFF_BACKUP_API_VERSION={[<i>dictionary</i>]}</p>
<p>Overwrite the 'actual', 'default', 'max' and/or 'min' value of the API VERSION using a YAML object, e.g. {actual: 201, default: 201}. This environment variable is rather meant for development and test purposes to change the values without modifying the code, so use with care.</p> <h2>RETURN CODES</h2>
<p>The following return codes have not been fully implemented so test before you rely on them. Also note that they can be combined, so that for example a return code 3 might be returned if a warning was found, then an error.</p>
<p>0 - OK</p>
<p>the action was completely successful</p>
<p>1 - ERROR</p>
<p>something fatal happened, the whole action failed</p>
<p>2 - WARNING</p>
<p>any kind of unexpected behavior without complete failure</p>
<p>4 - FILE ERROR</p>
<p>the action failed on a single file (or more), but it wasn’t the reason for a complete failure</p>
<p>8 - FILE WARNING</p>
<p>the action stumbled on a single file (or more), or detected differences in a comparaison</p>

<p><br/>
<b>Tip</b></p><p>any other error code can and should be reported as a bug.</p>
 <h2>BUGS</h2>
<p>See GitHub issues</p>
<p><i></i> &lt;https://github.com/rdiff-backup/rdiff-backup/issues&gt;</p>
<p>In doubt subscribe to and ask the mailing list</p>
<p><i></i> &lt;https://lists.nongnu.org/mailman/listinfo/rdiff-backup-users&gt;</p> <h2>AUTHORS</h2>
<p>•Ben Escoto <i></i> &lt;ben@emerose.org&gt; (retired)</p>

<p>•Eric Lavarde <i></i> &lt;ewl+rdiffbackup@lavar.de&gt; (active)</p> <h2>SEE ALSO</h2>
<p><b>rdiff-backup-old</b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1), <b><a href="/docs/linux/man/1-rdiff/">rdiff</a></b>(1), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1).</p>
<p>The main rdiff-backup web page is at <i></i> &lt;https://rdiff-backup.net/&gt;. It has more documentation, links to the mailing list and source code.</p>
