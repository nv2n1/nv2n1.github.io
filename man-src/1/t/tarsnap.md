---

title: "tarsnap(1)"
name: "tarsnap"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tarsnap/"
description: "tarsnap – manipulate remote encrypted backups"
---

<p><code>tarsnap</code> – manipulate remote encrypted backups</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tarsnap</code></td> <td>{<code>-c</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var> <code>-f</code> <var>archive-name</var> [<var>options</var>] [<var>files</var> | <var>directories</var>]</td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>-d</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var> <code>-f</code> <var>archive-name</var> [<var>options</var>]</td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>-t</code> | <code>-x</code>} <code>--keyfile</code> <var>key-file</var> <code>-f</code> <var>archive-name</var> [<var>options</var>] [<var>patterns</var>]</td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>-r</code>} <code>--keyfile</code> <var>key-file</var> <code>-f</code> <var>archive-name</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--list-archives</code>} <code>--keyfile</code> <var>key-file</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--print-stats</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var> [<code>-f</code> <var>archive-name</var>]</td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--recover</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--fsck</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--fsck-prune</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--initialize-cachedir</code>} <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td>{<code>--nuke</code>} <code>--keyfile</code> <var>key-file</var></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td><code>--verify-config</code></td> </tr>
</table><table> <tr> <td><code>tarsnap</code></td> <td><code>--version</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tarsnap</code> creates, reads, deletes, and otherwise manages online backups.</p>
<p>The first option to <code>tarsnap</code> is a mode indicator from the following list:</p>
<dl> 
<dt><code>-c</code></dt> 
<dd>Create an archive containing the specified items and name.</dd> 
<dt><code>-d</code></dt> 
<dd>Delete the specified archive.</dd> 
<dt><code>-t</code></dt> 
<dd>List archive contents to stdout.</dd> 
<dt><code>-x</code></dt> 
<dd>Extract to disk from the archive.</dd> 
<dt><code>-r</code></dt> 
<dd>Read the specified archive, convert it to a tar stream, and write it to stdout.</dd> 
<dt><code>--list-archives</code></dt> 
<dd>Print the names of archives stored. If the <code>-v</code> flag is specified one or more times, the creation time of each archive is also printed; if the <code>-v</code> flag is specified two or more times, the command line with which <code>tarsnap</code> was invoked to create each archive is also printed.</dd> 
<dt><code>--print-stats</code></dt> 
<dd>Print global statistics concerning the archives stored, and optionally information about individual archive(s). See &quot;PRINTING ARCHIVE STATISTICS&quot; below for information on the output format.</dd> 
<dt><code>--recover</code></dt> 
<dd>Recover a partial archive from a checkpoint if such an archive exists. This is also done automatically the next time an archive is created or deleted.</dd> 
<dt><code>--fsck</code></dt> 
<dd>Perform some integrity checks on the archives stored, and reconstruct the cache directory <var>cache-dir</var>. In the unlikely event that there are corrupted archives, <code>tarsnap</code> will exit and request that it be run with the <code>--fsck-prune</code> option.</dd> 
<dt><code>--fsck-prune</code></dt> 
<dd>Run as <code>--fsck</code>, but if corrupt archives are detected, prune the broken data.</dd> 
<dt><code>--initialize-cachedir</code></dt> 
<dd>Create and initialize the cachedir. This option is intended for the GUI and is not needed for command-line usage.</dd> 
<dt><code>--nuke</code></dt> 
<dd>Delete all of the archives stored. To protect against accidental data loss, <code>tarsnap</code> will ask you to type the text &quot;No Tomorrow&quot; when using the <code>--nuke</code> command.</dd> 
<dt><code>--verify-config</code></dt> 
<dd>Check the configuration file(s) for syntactic errors.</dd> 
<dt><code>--version</code></dt> 
<dd>Print version number of <code>tarsnap</code>, and exit.</dd>
</dl>
<p>In <code>-c</code> mode, each specified file or directory is added to the archive in the order specified on the command line. By default, the contents of each directory are also archived.</p>
<p>In <code>-t</code> or <code>-x</code> mode, the entire command line is read and parsed before the archive is opened. The pathnames or patterns on the command line indicate which items in the archive should be processed. Patterns are shell-style globbing patterns as documented in <a href="/docs/linux/man/1-tcsh/">tcsh</a>(1). Note that these follow the POSIX rules for pattern matching, e.g., ‘[]’ are special characters which can be escaped with a backslash.</p>
<p>Two concurrent create or delete operations may not be performed with the same key. Extracting or listing archives may be performed in parallel with any other operation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>@</code>archive-file</dt> 
<dd>(c mode only) The specified archive file is read and the entries in it will be appended to the current archive. If archive-file is “-” then the archive will be read from the standard input. As an example, <p><code><code>tarsnap</code> <code>-c</code> <code>--keyfile</code> <var>key-file</var> <code>--cachedir</code> <var>cache-dir</var> <code>-f</code> <var>mybackup</var> <code>@</code>backup.tar</code></p> reads the archive file backup.tar from disk and stores it using <code>tarsnap</code>.</dd> 
<dt><code>@@</code><var>archive-name</var></dt> 
<dd>(c mode only) The specified <code>tarsnap</code> archive is read and the entries in it will be appended to the current archive.</dd> 
<dt><code>--aggressive-networking</code></dt> 
<dd>(c mode only) Use multiple TCP connections to send data to the <code>tarsnap</code> server. If the upload rate is congestion-limited rather than being limited by individual bottleneck(s), this may allow tarsnap to use a significantly larger fraction of the available bandwidth, at the expense of slowing down any other network traffic.</dd> 
<dt><code>--archive-names</code> <var>filename</var></dt> 
<dd>Read a list of archive names from <var>filename</var>.</dd> 
<dt><code>-C</code> <var>directory</var></dt> 
<dd>(c and x modes only) In c mode, this changes the directory before adding the following files. In x mode, change directories after opening the archive but before extracting entries from the archive.</dd> 
<dt><code>--cachedir</code> <var>cache-dir</var></dt> 
<dd>(c, d, print-stats, and fsck modes only) Cache information about the archives stored by <code>tarsnap</code> in the directory <var>cache-dir</var>. The contents of this directory will not be backed up by <code>tarsnap</code>, so it should not be used for any other purpose. If the directory <var>cache-dir</var> is lost, it can be reconstructed by running <code>tarsnap</code> <code>--fsck</code>.</dd> 
<dt><code>--check-links</code></dt> 
<dd>(c mode only) Issue a warning message unless all links to each file are archived.</dd> 
<dt><code>--checkpoint-bytes</code> <var>bytespercheckpoint</var></dt> 
<dd>(c mode only) Create a checkpoint after every <var>bytespercheckpoint</var> bytes of uploaded data. The value <var>bytespercheckpoint</var> must be at least 1000000, and a higher value is recommended since creating a checkpoint in an archive can take a few seconds and several hundred kB of bandwidth.</dd> 
<dt><code>--chroot</code></dt> 
<dd>(x mode only) <code>chroot</code>() to the current directory after processing any <code>-C</code> options and before extracting any files.</dd> 
<dt><code>--configfile</code> <var>filename</var></dt> 
<dd>Add <var>filename</var> to the list of configuration files to be read; options set via these take priority over the default configuration files. This option can be specified multiple times, in which case all the files will be read; where settings conflict, the earlier configuration file will take priority.</dd> 
<dt><code>--creationtime</code> <var>X</var></dt> 
<dd>(c mode only) Manually specify a creation time (a unix timestamp) for the archive. This is unlikely to be useful when tarsnap is being invoked directly from the command line.</dd> 
<dt><code>--csv-file</code> <var>filename</var></dt> 
<dd>(use with <code>--print-stats</code>) Write statistics in CSV format to a file.</dd> 
<dt><code>--disk-pause</code> <var>X</var></dt> 
<dd>(c mode only) Pause for <var>X</var> ms between storing archive entries and after every 64 kB of file data. This will slow down <code>tarsnap</code> and thereby reduce its impact on other applications. For archiving files which are stored on an ATA disk and are not in the operating system disk cache, a value of <code>--disk-pause</code> <var>10</var> will approximately double the time taken.</dd> 
<dt><code>--dry-run</code></dt> 
<dd>(c mode only) Don't really create an archive; just simulate doing so. The list of paths added to an archive (if the <code>-v</code> option is used), progress messages (if the <code>--progress-bytes</code> option is used), and final statistics printed (if the <code>--print-stats</code> option is used) will be almost identical (typically within a few kB or a fraction of a percent) to if <code>tarsnap</code> is run without the <code>--dry-run</code> option. <p>Note that the <code>--maxbw</code> option does not work in combination with <code>--dry-run</code>, since no bandwidth is actually used, and that since <code>tarsnap</code> does not contact the <code>tarsnap</code> server when performing a dry run, it will not detect an attempt to create an archive with the same name as one which already exists. If an existing archive is being copied via <code>@@</code><var>archive-name</var>, then some network bandwidth will be used while <code>tarsnap</code> reads metadata about <var>archive-name</var> from the tarsnap server.</p> <p>Furthermore, <code>--dry-run</code> will not check whether the cache directory is out of sync.</p> </dd> 
<dt><code>--dry-run-metadata</code></dt> 
<dd>(c mode only) Don't really create an archive; just simulate doing so. This is similar to <code>--dry-run</code>, except that it doesn't read any files; it only processes filesystem metadata. <p>This is significantly faster than a regular <code>--dry-run</code>, but it is still suitable for checking which filesystem entries will be archived (with <code>-v</code>), or getting the total uncompressed archive size (via <code>--totals</code> or <code>--progress-bytes</code>).</p> <p>This option cannot be used with <code>--print-stats</code>.</p> </dd> 
<dt><code>--dump-config</code></dt> 
<dd>Print out the command-line and all non-blank lines read from config files.</dd> 
<dt><code>--exclude</code> <var>pattern</var></dt> 
<dd>(c, x, and t modes only) Do not process files or directories that match the specified pattern. Note that exclusions take precedence over patterns or filenames specified on the command line.</dd> 
<dt><code>-f</code> <var>archive-name</var></dt> 
<dd>(c, d, x, t, r, list-archives, and print-stats modes only) Operate on the archive <var>archive-name</var>. In mode c, if archive creation is interrupted by ^Q, the SIGQUIT signal, or reaching the bandwidth limit specified via a <code>--maxbw</code> option, the archive will be stored with &quot;.part&quot; appended to its name. In mode print-stats, if <var>archive-name</var> is *, statistics will be printed for every archive. In the print-stats and d modes, <code>-f</code> <var>archive-name</var> can be specified multiple times, in which case the operation (printing statistics, or deletion) will be performed for each of the specified archives. <p>Note that each archive created must have a different name; consequently many users find it useful to include timestamps in archive names when repeatedly creating archives from the same files/directories (e.g., daily backups).</p> <p>As a special case, if used with <code>--list-archives</code> <code>--hashes</code> then <code>-f</code> indicates a <var>tapehash</var> instead of an <var>archive-name</var>, and will print metadata about the specified archive(s). This combination of options is intended for the GUI and is not needed for command-line usage. (<code>-f</code> cannot be used with <code>--list-archives</code> if it does not also include <code>--hashes</code>.)</p> </dd> 
<dt><code>--force-resources</code></dt> 
<dd>Force the decryption of a passphrase-encrypted key file to proceed even if it is anticipated to require an excessive amount of memory or CPU time.</dd> 
<dt><code>-H</code></dt> 
<dd>(c mode only) Symbolic links named on the command line will be followed; the target of the link will be archived, not the link itself.</dd> 
<dt><code>-h</code></dt> 
<dd>(c mode only) Synonym for <code>-L</code>.</dd> 
<dt><code>--hashes</code></dt> 
<dd>(list-archives mode only) Print hashes of archive names. If the <code>-v</code> flag is specified one or more times, print the archive name as well. <p>This option is intended for the GUI and is not needed for command-line usage.</p> </dd> 
<dt><code>--humanize-numbers</code></dt> 
<dd>Use SI prefixes to make numbers printed by <code>--print-stats</code> and SIGINFO more readable.</dd> 
<dt><code>-I</code></dt> 
<dd>Synonym for <code>-T</code>.</dd> 
<dt><code>--include</code> <var>pattern</var></dt> 
<dd>(c, x, and t modes only) Process only files or directories that match the specified pattern. Note that exclusions specified with <code>--exclude</code> take precedence over inclusions. If no inclusions are explicitly specified, all entries are processed by default. The <code>--include</code> option is especially useful when filtering archives. For example, the command <p><code><code>tarsnap</code> <code>-c</code> <code>-f</code> <var>foo-backup</var> <code>--include='*foo*'</code> <code>@@</code><var>all-backup</var></code></p> creates a new archive <var>foo-backup</var> containing only the entries from <var>all-backup</var> containing the string ‘foo’.</dd> 
<dt><code>--insane-filesystems</code></dt> 
<dd>(c mode only) Allow descent into synthetic filesystems such as procfs. Normally archiving of such filesystems is a silly thing to do, hence the name of the option.</dd> 
<dt><code>--iso-dates</code></dt> 
<dd>(t mode only) Print file and directory dates as yyyy-mm-dd hh:mm:ss. <p>The default is to use the same format as 'ls -l': If the files were modified within the past six months, print the month, day, hour, and minutes; otherwise, print the month, day, and year.</p> </dd> 
<dt><code>-k</code></dt> 
<dd>(x mode only) Do not overwrite existing files. In particular, if a file appears more than once in an archive, later copies will not overwrite earlier copies.</dd> 
<dt><code>--keep-going</code></dt> 
<dd>(d and print-stats modes only) Continue deleting or printing statistics after finding that one of the archives specified does not exist.</dd> 
<dt><code>--keep-newer-files</code></dt> 
<dd>(x mode only) Do not overwrite existing files that are newer than the versions appearing in the archive being extracted.</dd> 
<dt><code>--keyfile</code> key-file</dt> 
<dd>(all modes) Obtain encryption, authentication, and access keys from <var>key-file</var>. This file should have been generated by <a href="/docs/linux/man/1-tarsnap-keygen/">tarsnap-keygen</a>(1).</dd> 
<dt><code>-L</code></dt> 
<dd>(c mode only) All symbolic links will be followed. Normally, symbolic links are archived as such. With this option, the target of the link will be archived instead.</dd> 
<dt><code>-l</code></dt> 
<dd>This is a synonym for the <code>--check-links</code> option.</dd> 
<dt><code>--lowmem</code></dt> 
<dd>(c mode only) Reduce memory usage by not caching small files. This may be useful when backing up files of average size less than 1 MB if the available RAM in kilobytes is less than the number of files being backed up.</dd> 
<dt><code>-m</code></dt> 
<dd>(x mode only) Do not extract modification time. By default, the modification time is set to the time stored in the archive.</dd> 
<dt><code>--maxbw</code> <var>numbytes</var></dt> 
<dd>(c mode only) Interrupt archival if more than <var>numbytes</var> bytes of upstream bandwidth is used (see INTERRUPTING ARCHIVAL below for details).</dd> 
<dt><code>--maxbw-rate</code> <var>bytespersecond</var></dt> 
<dd>Limit download and upload bandwidth used to <var>bytespersecond</var> bytes per second.</dd> 
<dt><code>--maxbw-rate-down</code> <var>bytespersecond</var></dt> 
<dd>Limit download bandwidth used to <var>bytespersecond</var> bytes per second.</dd> 
<dt><code>--maxbw-rate-up</code> <var>bytespersecond</var></dt> 
<dd>Limit upload bandwidth used to <var>bytespersecond</var> bytes per second.</dd> 
<dt><code>-n</code></dt> 
<dd>(c mode only) Do not recursively archive the contents of directories.</dd> 
<dt><code>--newer</code> <var>date</var></dt> 
<dd>(c, x, t modes only) Only include files and directories newer than the specified date. This compares ctime entries.</dd> 
<dt><code>--newer-mtime</code> <var>date</var></dt> 
<dd>(c mode only) Like <code>--newer</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--newer-than</code> filename</dt> 
<dd>(c mode only) Only include files and directories newer than the specified file. This compares ctime entries.</dd> 
<dt><code>--newer-mtime-than</code> filename</dt> 
<dd>(c mode only) Like <code>--newer-than</code>, except it compares mtime entries instead of ctime entries.</dd> 
<dt><code>--no-aggressive-networking</code></dt> 
<dd>Ignore any <code>aggressive-networking</code> option specified in a configuration file.</dd> 
<dt><code>--no-config-exclude</code></dt> 
<dd>Ignore any <code>exclude</code> option specified in a configuration file. Normally <code>exclude</code> options specified via configuration files and the command line all take effect.</dd> 
<dt><code>--no-config-include</code></dt> 
<dd>Ignore any <code>include</code> option specified in a configuration file. Normally <code>include</code> options specified via configuration files and the command line all take effect.</dd> 
<dt><code>--no-default-config</code></dt> 
<dd>Do not read the default configuration files /etc/tarsnap.conf, $XDG_CONFIG_HOME/tarsnap/tarsnap.conf, and ~/.tarsnaprc.</dd> 
<dt><code>--no-disk-pause</code></dt> 
<dd>Ignore any <code>disk-pause</code> option specified in a configuration file.</dd> 
<dt><code>--no-force-resources</code></dt> 
<dd>Ignore any <code>force-resources</code> option specified in a configuration file.</dd> 
<dt><code>--no-humanize-numbers</code></dt> 
<dd>Ignore any <code>humanize-numbers</code> option specified in a configuration file.</dd> 
<dt><code>--no-insane-filesystems</code></dt> 
<dd>Ignore any <code>insane-filesystems</code> option specified in a configuration file.</dd> 
<dt><code>--no-iso-dates</code></dt> 
<dd>Ignore any <code>iso-dates</code> option specified in a configuration file.</dd> 
<dt><code>--no-maxbw</code></dt> 
<dd>Ignore any <code>maxbw</code> option specified in a configuration file.</dd> 
<dt><code>--no-maxbw-rate-down</code></dt> 
<dd>Ignore any <code>maxbw-rate-down</code> option specified in a configuration file. If a <code>maxbw-rate</code> option is specified in a configuration file, it will not affect the download bandwidth used, but may affect the upload bandwidth used (unless <code>--no-maxbw-rate-up</code> is also specified).</dd> 
<dt><code>--no-maxbw-rate-up</code></dt> 
<dd>Ignore any <code>maxbw-rate-up</code> option specified in a configuration file. If a <code>maxbw-rate</code> option is specified in a configuration file, it will not affect the upload bandwidth used, but may affect the download bandwidth used (unless <code>--no-maxbw-rate-down</code> is also specified).</dd> 
<dt><code>--no-noatime</code></dt> 
<dd>Ignore any <code>noatime</code> option specified in a configuration file.</dd> 
<dt><code>--no-nodump</code></dt> 
<dd>Ignore any <code>nodump</code> option specified in a configuration file.</dd> 
<dt><code>--no-print-stats</code></dt> 
<dd>Ignore any <code>print-stats</code> option specified in a configuration file.</dd> 
<dt><code>--no-progress-bytes</code></dt> 
<dd>Ignore any <code>progress-bytes</code> option specified in a configuration file.</dd> 
<dt><code>--no-quiet</code></dt> 
<dd>Ignore any <code>quiet</code> option specified in a configuration file.</dd> 
<dt><code>--no-retry-forever</code></dt> 
<dd>Ignore any <code>retry-forever</code> option specified in a configuration file.</dd> 
<dt><code>--no-snaptime</code></dt> 
<dd>Ignore any <code>snaptime</code> option specified in a configuration file.</dd> 
<dt><code>--no-store-atime</code></dt> 
<dd>Ignore any <code>store-atime</code> option specified in a configuration file.</dd> 
<dt><code>--no-totals</code></dt> 
<dd>Ignore any <code>totals</code> option specified in a configuration file.</dd> 
<dt><code>--noatime</code></dt> 
<dd>(c mode only) Ask the operating system to not update the atime when reading files or directories. Not supported by all operating systems and filesystems.</dd> 
<dt><code>--nodump</code></dt> 
<dd>(c mode only) Honor the nodump file flag by skipping this file or directory.</dd> 
<dt><code>--noisy-warnings</code></dt> 
<dd>Be verbose when warning about network glitches. This is probably only useful for debugging purposes.</dd> 
<dt><code>--normalmem</code></dt> 
<dd>Ignore any <code>lowmem</code> or <code>verylowmem</code> option specified in a configuration file.</dd> 
<dt><code>--null</code></dt> 
<dd>(use with <code>-I</code>, <code>-T</code>, or <code>-X</code>) Synonym for <code>--null-input</code>. Kept for historical reasons and compatibility with other tar utilities.</dd> 
<dt><code>--null-input</code></dt> 
<dd>(use with <code>-I</code>, <code>-T</code>, or <code>-X</code>) Filenames, archive names, and patterns are separated by null characters, not by newlines. This is often used to read filenames output by the <code>-print0</code> option to <a href="/docs/linux/man/1-find/">find</a>(1).</dd> 
<dt><code>--null-output</code></dt> 
<dd>(x, t, list-archives, and print-stats modes only) Archive names, filenames, and lines in output are separated by null characters, not by newlines. <p>If there are multiple fields on a line, they will be separated by two null characters. If a command line is printed within one of those fields, each argument will be separated by three null characters.</p> </dd> 
<dt><code>--numeric-owner</code></dt> 
<dd>(x mode only) Ignore symbolic user and group names when restoring archives to disk, only numeric uid and gid values will be obeyed.</dd> 
<dt><code>-O</code></dt> 
<dd>(x and t modes only) In extract (-x) mode, files will be written to standard out rather than being extracted to disk. In list (-t) mode, the file listing will be written to stderr rather than the usual stdout.</dd> 
<dt><code>-o</code></dt> 
<dd>(x mode only) Use the user and group of the user running the program rather than those specified in the archive. Note that this has no significance unless <code>-p</code> is specified, and the program is being run by the root user. In this case, the file modes and flags from the archive will be restored, but ACLs or owner information in the archive will be discarded.</dd> 
<dt><code>--one-file-system</code></dt> 
<dd>(c mode only) Do not cross mount points.</dd> 
<dt><code>-P</code></dt> 
<dd>(c, x, and t modes only) Preserve pathnames. By default, absolute pathnames (those that begin with a / character) have the leading slash removed both when creating archives and extracting from them. Also, <code>tarsnap</code> will refuse to extract archive entries whose pathnames contain .. or whose target directory would be altered by a symlink. This option suppresses these behaviors.</dd> 
<dt><code>-p</code></dt> 
<dd>(x mode only) Preserve file permissions. Attempt to restore the full permissions, including owner, file modes, file flags and ACLs, if available, for each item extracted from the archive. By default, newly-created files are owned by the user running <code>tarsnap</code>, the file mode is restored for newly-created regular files, and all other types of entries receive default permissions. If <code>tarsnap</code> is being run by root, the default is to restore the owner unless the <code>-o</code> option is also specified.</dd> 
<dt><code>--passphrase</code> <var>method:arg</var></dt> 
<dd>Read the passphrase using the specified method. <dl> 
<dt><var>dev:tty-stdin</var></dt> 
<dd>Attempt to read the passphrase from /dev/tty; if that fails, read it from stdin. This is the default behaviour.</dd> 
<dt><var>dev:stdin-once</var></dt> 
<dd>Attempt to read the passphrase from stdin, and do so only once even when encrypting. This cannot be used if <var>infile</var> is also stdin (aka '-').</dd> 
<dt><var>dev:tty-once</var></dt> 
<dd>Attempt to read the passphrase from /dev/tty, and do so only once even when encrypting.</dd> 
<dt><var>env:VAR</var></dt> 
<dd>Read the passphrase from the environment variable specified by <var>VAR</var>.  <p>Storing a passphrase in an environment variable may be a security risk.</p> Only use this option if you are certain that you know what you are doing.</dd> 
<dt><var>file:FILENAME</var></dt> 
<dd>Read the passphrase from the file specified by <var>FILENAME</var>.  <p>Storing a passphrase in a file may be a security risk.</p> Only use this option if you are certain that you know what you are doing.</dd> </dl> </dd> 
<dt><code>--print-stats</code></dt> 
<dd>(c and d modes only) Print statistics for the archive being created (c mode) or delete (d mode). See &quot;PRINTING ARCHIVE STATISTICS&quot; below for information on the output format.</dd> 
<dt><code>--progress-bytes</code> <var>X</var></dt> 
<dd>Display a progress message (as if generated from SIGUSR1 or SIGINFO) after processing each <var>X</var> bytes. Occurs at most once per file.</dd> 
<dt><code>-q</code> (<code>--fast-read</code>)</dt> 
<dd>(x and t modes only) Extract or list only the first archive entry that matches each pattern or filename operand. Exit as soon as each specified pattern or filename has been matched. By default, the archive is always read to the very end, since there can be multiple entries with the same name and, by convention, later entries overwrite earlier entries. This option is provided as a performance optimization.</dd> 
<dt><code>--quiet</code></dt> 
<dd>Avoid printing some warnings. Currently the warnings which are silenced by this option are &quot;Removing leading '/' ...&quot;, &quot;Not adding cache directory to archive&quot;, &quot;... file may have grown while being archived&quot;, and &quot;Skipping entry on filesystem of type ...&quot;, but it is likely that other warnings will be silenced by this option in future versions of <code>tarsnap</code>.</dd> 
<dt><code>--resume-extract</code></dt> 
<dd>(x mode only) Don't extract files whose filesize and mtime matches existing files on the disk. Primarily used to resume an archive extraction which was interrupted. The mtime comparison ignores sub-second timestamp precision, as this is not supported on all filesystems. This differs from <code>-k</code> in that <code>--resume-extract</code> will overwrite a file if the size or modification time do not match, as can happen if tarsnap is killed partway through extracting a file.</dd> 
<dt><code>--retry-forever</code></dt> 
<dd>This option causes tarsnap to continue trying to reconnect to the tarsnap server forever, instead of giving up after 5-10 minutes. This may be useful for people with excessively flaky networks, or on mobile devices which regularly lose their internet connections for extended periods of time. This is not enabled by default since continued failures generally indicate a problem which should be investigated by the user.</dd> 
<dt><code>-S</code></dt> 
<dd>(x mode only) Extract files as sparse files. For every block on disk, check first if it contains any non-NULL bytes and seek over it otherwise. This works similar to the conv=sparse option of dd.</dd> 
<dt><code>-s</code> <var>pattern</var></dt> 
<dd>Modify file or archive member names according to pattern. The pattern has the format /old/new/[gps]. old is a basic regular expression. If it doesn't apply, the pattern is skipped. new is the replacement string of the matched part. ~ is substituted with the match, \1 to \9 with the contents of the corresponding captured group. The optional trailing g specifies that matching should continue after the matched part and stop on the first unmatched pattern. The optional trailing s specifies that the pattern applies to the value of symbolic links. The optional trailing p specifies that after a successful substitution the original path name and the new path name should be printed to standard error.</dd> 
<dt><code>--snaptime</code> filename</dt> 
<dd>(c mode only) This option MUST be specified when creating a backup from a filesystem snapshot, and filename must have a modification time prior to when the filesystem snapshot was created. (This is necessary to prevent races between file modification and snapshot creation which could result in <code>tarsnap</code> failing to recognize that a file has been modified.)</dd> 
<dt><code>--store-atime</code></dt> 
<dd>(c mode only) Enable the storing of file access times. The default behaviour of <code>tarsnap</code> is to not store file access times, since this can cause a significant amount of bandwidth and storage to be wasted when the same set of files are archived several times (e.g., if daily backup archives are created) due to <code>tarsnap</code> itself accessing files and thereby causing their access times to be changed.</dd> 
<dt><code>--strip-components</code> <var>count</var></dt> 
<dd>(x mode only) Remove the specified number of leading path elements. Pathnames with fewer elements will be silently skipped. Note that the pathname is edited after checking inclusion/exclusion patterns but before security checks.</dd> 
<dt><code>-T</code> <var>filename</var></dt> 
<dd>(c, x, and t modes only) In x or t mode, <code>tarsnap</code> will read the list of names to be extracted from filename. In c mode, <code>tarsnap</code> will read names to be archived from filename. The special name “-C” on a line by itself will cause the current directory to be changed to the directory specified on the following line. Names are terminated by newlines unless <code>--null-input</code> is specified. Note that <code>--null-input</code> also disables the special handling of lines containing “-C”. If filename is “-” then the list of names will be read from the standard input. Note: If you are generating lists of files using <a href="/docs/linux/man/1-find/">find</a>(1), you probably want to use <code>-n</code> as well.</dd> 
<dt><code>--totals</code></dt> 
<dd>(c mode only) Print the size of the archive after creating it. This option is provided mainly for compatibility with GNU tar; in most situations the <code>--print-stats</code> option will be far more useful.</dd> 
<dt><code>-U</code></dt> 
<dd>(x mode only) Unlink files before creating them. Without this option, <code>tarsnap</code> overwrites existing files, which preserves existing hardlinks. With this option, existing hardlinks will be broken, as will any symlink that would affect the location of an extracted file.</dd> 
<dt><code>-v</code></dt> 
<dd>(c, d, t, x, and list-archives modes only) Produce verbose output. In create and extract modes, <code>tarsnap</code> will list each file name as it is read from or written to the archive. In delete mode, <code>tarsnap</code> will list the name of each archive as it is deleted. In list mode, <code>tarsnap</code> will produce output similar to that of <a href="/docs/linux/man/1-ls/">ls</a>(1). Additional <code>-v</code> options will provide additional detail.</dd> 
<dt><code>--verify-config</code></dt> 
<dd>Check the configuration file(s) for syntactic errors.</dd> 
<dt><code>--version</code></dt> 
<dd>Print version number of <code>tarsnap</code>, and exit.</dd> 
<dt><code>--verylowmem</code></dt> 
<dd>(c mode only) Reduce memory usage, by approximately a factor of 2 beyond the memory usage when <code>--lowmem</code> is specified, by not caching anything.</dd> 
<dt><code>-w</code></dt> 
<dd>(c and x modes only) Ask for confirmation for every action.</dd> 
<dt><code>-X</code> <var>filename</var></dt> 
<dd>(c, x, and t modes only) Read a list of exclusion patterns from the specified file. See <code>--exclude</code> for more information about the handling of exclusions.</dd>
</dl> <h2>SIGNALS</h2>
<p><code>tarsnap</code> handles the following signals:</p>
<dl> 
<dt>SIGUSR1 &amp; SIGINFO</dt> 
<dd>On receipt of the SIGUSR1 signal or (on platforms where it exists) the SIGINFO signal, <code>tarsnap</code> prints the current file or directory being processed, and (for files) its progress within the file. It also prints the number of files and the number of uncompressed bytes processed. Note that due to network buffering the file position will not align precisely with how much data has been sent to or received from the <code>tarsnap</code> server.</dd> 
<dt>SIGSTOP &amp; SIGTSTP</dt> 
<dd>On receipt of a SIGSTOP or SIGTSTP signal, the kernel will suspend the <code>tarsnap</code> process. Upon receiving a SIGCONT signal, <code>tarsnap</code> will reconnect to the server (if necessary) and continue the specified task.</dd> 
<dt>SIGUSR2</dt> 
<dd>On receipt of the SIGUSR2 signal, if <code>tarsnap</code> is creating an archive (mode c), it will create a checkpoint at the current position.</dd> 
<dt>SIGQUIT</dt> 
<dd>On receipt of the SIGQUIT signal, if <code>tarsnap</code> is creating an archive (mode c) it will truncate the archive at the current position and exit (see &quot;INTERRUPTING ARCHIVAL&quot; below).</dd>
</dl> <h2>PRINTING ARCHIVE STATISTICS</h2>
<p>There are four commands which print statistics about archives:</p>
<ul> <li>Global statistics: <p><code><code>tarsnap</code> <code>--print-stats</code></code></p> </li> <li>Global statistics and info about specific archive(s): <p><code><code>tarsnap</code> <code>--print-stats</code> <code>-f</code> <var>archive-name1</var> [<code>-f</code> <var>...</var>]</code></p> </li> <li>Global statistics and info about all archives: <p><code><code>tarsnap</code> <code>--print-stats</code> <code>-f</code> <var>'*'</var></code></p> </li> <li>Global statistics and info about the archive(s) that were just created or deleted: <p><code><code>tarsnap</code> <code>-c</code> <code>--print-stats</code> <code>-f</code> <var>archive-name</var> <var>DIR</var></code></p> <p><code><code>tarsnap</code> <code>-d</code> <code>--print-stats</code> <code>-f</code> <var>archive-name1</var> [<code>-f</code> <var>...</var>]</code></p> </li>
</ul>
<p><code>tarsnap</code> will print a table in the following format:</p> <pre>                                       Total size  Compressed size
All archives                         104491640436      51510524844
  (unique data)                       14830618089       7733620463
This archive                            808723344        289077325
New data                                 17858641          5658308</pre> <p>In this example, the combined size of all archives stored by <code>tarsnap</code> using the same keys is 104 GB, and the combined size post-compression would be 51 GB; but after removing duplicate blocks, there is only 14.8 GB which is compressed down to 7.7 GB. (It is this 7.7 GB which is stored via the Tarsnap service and must thus be paid for.) The newly created archive is 808 MB in size (compressible to 289 MB), but only 17.8 MB of the data is new, and after compression only 5.6 MB is uploaded to the Tarsnap server.</p>
<p>When <code>tarsnap</code> <code>--print-stats</code> is executed as a command, the table is printed to the standard output; when the <code>--print-stats</code> option is used while creating or deleting archives, the table is printed to the standard error device.</p>
<p>Global statistics are calculated based on the current cache directory, without using the keyfile or querying the Tarsnap servers.</p> <h2>INTERRUPTING ARCHIVAL</h2>
<p>Upon receipt of the <code>SIGQUIT</code> signal or ^Q, or if the bandwidth limit specified via a <code>--maxbw</code> option is reached, <code>tarsnap</code> will interrupt the creation of an archive and truncate it at the current position. When an archive is truncated, it will be named according to the user-specified name plus &quot;.part&quot; to denote the fact that it is incomplete. Such a truncated archive may be useful in its own right, but also offers the benefit that future attempts to archive the same data will be faster and use less bandwidth.</p> <h2>FIREWALLS</h2>
<p><code>tarsnap</code> communicates with the <code>tarsnap</code> server via a TCP connection to port 9279; in some environments it may be necessary to add a firewall rule to allow outgoing TCP connections to this port. At the present time (July 2009) there is only one IP address in use for the <code>tarsnap</code> server, so network administrators may wish to hard-code that IP address; however, it is likely that at some point in the future that IP address will change and/or other IP addresses will be added.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <code>tarsnap</code>:</p>
<dl> 
<dt><code>LANG</code></dt> 
<dd>The locale to use. See <a href="/docs/linux/man/7-environ/">environ</a>(7) for more information.</dd> 
<dt><code>TZ</code></dt> 
<dd>The timezone to use when displaying dates. See <a href="/docs/linux/man/7-environ/">environ</a>(7) for more information.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/tarsnap.conf</dt> 
<dd>The system global <code>tarsnap</code> configuration file. Parameters specified here only take effect if they are not specified via the current user's local configuration file or via the command line.</dd> 
<dt>$XDG_CONFIG_HOME/tarsnap/tarsnap.conf</dt> 
<dd>A <code>tarsnap</code> configuration file for the current user. If the environment variable <code>XDG_CONFIG_HOME</code> is empty, the default value of ~/.config/tarsnap/tarsnap.conf will be used. Parameters specified here take effect unless they are specified via ~/.tarsnaprc or the command line.</dd> 
<dt>~/.tarsnaprc</dt> 
<dd>Another location for the <code>tarsnap</code> configuration file for the current user. Parameters specified here take effect unless they are specified via the command line.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>tarsnap</code> utility exits 0 on success, and &gt;0 if an error occurs.</p>
<p>An exit code of 2 indicates that an error has occurred and the server-side state was modified.</p> <h2>EXAMPLES</h2>
<p>Register with the server and generate keys:</p>
<p><code><code>tarsnap-keygen</code> <code>--keyfile</code> /usr/tarsnap.key <code>--user</code> <var>me@example.com</var> <code>--machine</code> <var>myserver</var></code></p>
<p>Perform a backup of /usr/home and /other/stuff/to/backup:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>--cachedir</code> /usr/tarsnap-cache <code>-c</code> <code>-f</code> <var>backup-2008-04-24</var> /usr/home /other/stuff/to/backup</code></p>
<p>Perform another backup, a day later; this is much faster since tarsnap will avoid storing data which was previously stored:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>--cachedir</code> /usr/tarsnap-cache <code>-c</code> <code>-f</code> <var>backup-2008-04-25</var> /usr/home /other/stuff/to/backup</code></p>
<p>List the archives:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>--list-archives</code></code></p>
<p>Delete the first backup, leaving the second backup intact:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>--cachedir</code> /usr/tarsnap-cache <code>-d</code> <code>-f</code> <var>backup-2008-04-24</var></code></p>
<p>List the files in the remaining backup:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>-tv</code> <code>-f</code> <var>backup-2008-04-25</var></code></p>
<p>Restore two users' home directories from the backup:</p>
<p><code><code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>-x</code> <code>-f</code> <var>backup-2008-04-25</var> usr/home/auser usr/home/anotheruser</code></p>
<p>In /etc/crontab to create a backup of the entire system at 10:32 each day:</p>
<p><code>32 10 * * * root <code>tarsnap</code> <code>--keyfile</code> /usr/tarsnap.key <code>--cachedir</code> /usr/tarsnap-cache <code>-c</code> <code>-f</code> <var>backup-`date +\%Y\%m\%d`</var> /</code></p>
<p>Note that the <code>--keyfile</code> and <code>--cachedir</code> options can be specified via the <a href="/docs/linux/man/5-tarsnap-conf/">tarsnap.conf</a>(5) configuration file, in which case they may be omitted from the command line.</p> <h2>SECURITY</h2>
<p>Certain security issues are common to many archiving programs, including <code>tarsnap</code>. In particular, carefully-crafted archives can request that <code>tarsnap</code> extract files to locations outside of the target directory. This can potentially be used to cause unwitting users to overwrite files they did not intend to overwrite. If the archive is being extracted by the superuser, any file on the system can potentially be overwritten. There are three ways this can happen. Although <code>tarsnap</code> has mechanisms to protect against each one, savvy users should be aware of the implications:</p>
<ul> <li>Archive entries can have absolute pathnames. By default, <code>tarsnap</code> removes the leading / character from filenames before restoring them to guard against this problem.</li> <li>Archive entries can have pathnames that include .. components. By default, <code>tarsnap</code> will not extract files containing .. components in their pathname.</li> <li>Archive entries can exploit symbolic links to restore files to other directories. An archive can restore a symbolic link to another directory, then use that link to restore a file into that directory. To guard against this, <code>tarsnap</code> checks each extracted path for symlinks. If the final path element is a symlink, it will be removed and replaced with the archive entry. If <code>-U</code> is specified, any intermediate symlink will also be unconditionally removed. If neither <code>-U</code> nor <code>-P</code> is specified, <code>tarsnap</code> will refuse to extract the entry.</li>
</ul>
<p>Although <code>tarsnap</code> cryptographically signs archives in such a manner that it is believed to be unfeasible for an attacker to forge an archive without having possession of <var>key-file</var>, you may wish to examine the contents of archive(s) with</p>
<p><code><code>tarsnap</code> <code>-t</code> <code>--keyfile</code> <var>key-file</var> <code>-f</code> <var>archive-name</var></code></p><p>before extraction. Note that the <code>-P</code> option to <code>tarsnap</code> disables the security checks above and allows you to extract an archive while preserving any absolute pathnames, .. components, or symlinks to other directories.</p><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tarsnap-keygen/">tarsnap-keygen</a>(1), <a href="/docs/linux/man/5-tar/">tar</a>(5), <a href="/docs/linux/man/5-tarsnap-conf/">tarsnap.conf</a>(5)</p> <h2>HISTORY</h2>
<p>A <code>tar</code> command appeared in Seventh Edition Unix, which was released in January, 1979. There have been numerous other implementations, many of which extended the file format. John Gilmore's <code>pdtar</code> public-domain implementation (circa November, 1987) was quite influential, and formed the basis of GNU tar. GNU tar was included as the standard system tar in FreeBSD beginning with FreeBSD 1.0, but was replaced by Tim Kientzle's <code>bsdtar</code> utility and <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3) library in FreeBSD 5.3.</p>
<p><code>tarsnap</code> is built around <code>bsdtar</code> and <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3).</p> <h2>BUGS</h2>
<p>This program follows ISO/IEC 9945-1:1996 (“POSIX.1”) for the definition of the <code>-l</code> option to <a href="/docs/linux/man/5-tar/">tar</a>(5). Note that GNU tar prior to version 1.15 treated <code>-l</code> as a synonym for the <code>--one-file-system</code> option.</p>
<p>To archive a file called @foo, @@foo, or -foo you must specify it as ./@foo, ./@@foo, or ./-foo, respectively.</p>
<p>In create mode, a leading ./ is always removed. A leading / is stripped unless the <code>-P</code> option is specified.</p>
<p>Hard link information may be lost if an archive file which is included via the <code>@</code>archive-file option is in a non-&quot;tar&quot; format. (This is a consequence of the incompatible ways that different archive formats store hardlink information.)</p>
<p>There are alternative long options for many of the short options that are deliberately not documented.</p>
<p>The limit specified by a <code>--maxbw</code> option is not strictly enforced; in particular, due to the need to cleanly terminate an archive, the amount of bandwidth used may slightly exceed the limit.</p>
<p>If <code>tarsnap</code> is run with standard input, standard output, and standard error redirected and inside a chroot where terminal devices are not exposed, ^Q will not be mapped to SIGQUIT and will consequently not trigger the truncation of the current archive.</p>
