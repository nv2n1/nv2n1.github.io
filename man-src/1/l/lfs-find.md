---
title: "lfs-find(1)"
name: "lfs-find"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-find/"
description: "lfs-find – Lustre client utility to list files with specific attributes"
---

<p>lfs-find – Lustre client utility to list files with specific attributes</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs find</code></td> <td><i>DIRECTORY</i>|<i>FILENAME</i> ... <br/> [[<b>!</b>] <b>--atime</b>|<b>-A</b> [<b>-+</b>]<i>N</i>[<i>smhdwy</i>]] <br/> [[<b>!</b>] <b>--attrs</b>=[<i>^</i>]<i>ATTR</i>[,...]] <br/> [[<b>!</b>] <b>--blocks</b>|<b>-b</b> [<b>+-</b>]<i>N</i>] <br/> [[<b>!</b>] <b>--btime</b>|<b>-B</b>|<b>--crtime</b> [<b>+-</b>]<i>N</i>[<i>smhdwy</i>]] <br/> [[<b>!</b>] <b>--ctime</b>|<b>-C</b> [<b>+-</b>]<i>N</i>[<i>smhdwy</i>]] <br/> [[<b>!</b>] <b>--component-count</b>|<b>--comp-count</b> [<b>+-</b>]<i>N</i>] <br/> [[<b>!</b>] <b>--component-end</b>|<b>--comp-end</b>|<b>-E</b> [<b>+-</b>]<i>N</i>[<b>KMGTPE</b>]] <br/> [[<b>!</b>] <b>--component-flags</b>|<b>--comp-flags</b> [<i>^</i>]<i>FLAG</i>, ...] <br/> [[<b>!</b>] <b>--component-start</b>|<b>--comp-start</b> [<b>+-</b>]<i>N</i>[<b>KMGTPE</b>]] <br/> [[<b>!</b>] <b>--extension-size</b>|<b>-z</b> [<b>+-</b>]<i>N</i>[<b>KMG</b>]] <br/> [[<b>!</b>] <b>--foreign</b> [<i>TYPE</i>]] <br/> [[<b>!</b>] <b>--gid</b>|<b>-g</b>|<b>--group</b>|<b>-G</b> <i>GNAME</i>|<i>GID</i>] [<b>--help</b>|<b>-h</b>] <br/> [[<b>!</b>] <b>--layout</b>|<b>-L</b> <b>mdt</b>|<b>raid0</b>|<b>released</b>] [<b>--lazy</b>|<b>-l</b>] [<b>--ls</b>] <br/> [[<b>!</b>] <b>--links</b> [<b>+-</b>]<i>N</i>] [<b>--maxdepth</b>|<b>-D</b> <i>N</i>] [<b>--mindepth</b>|<b>-d</b> <i>N</i>] <br/> [[<b>!</b>] <b>--mdt</b>|<b>--mdt-index</b>|<b>-m</b> <i>UUID</i>|<i>INDEX</i>|<i>INDEX_RANGE</i>, ...] <br/> [[<b>!</b>] <b>--mdt-count</b>|<b>-T</b> [<b>+-</b>]<i>N]</i> <br/> [[<b>!</b>] <b>--mdt-hash</b>|<b>-H</b> [<i>^</i>]<i>HASHFLAG</i>,[<i>^</i>]<i>HASHTYPE</i>, ...] <br/> [[<b>!</b>] <b>--mirror-count</b>|<b>-N</b> [<b>+-</b>]<i>N</i>] [[<b>!</b>] <b>--mirror-state</b> [<i>^</i>]<i>STATE</i>] <br/> [[<b>!</b>] <b>--mtime</b>|<b>-M</b> [<b>-+</b>] <i>N</i>[<i>smhdwy</i>]] [[<b>!</b>] <b>--name</b>|<b>-n</b> <i>PATTERN</i>] <br/> [[<b>!</b>] <b>--newer</b>[<b>XY</b>] <i>REFERENCE</i>] [[<b>!</b>] <b>--ost</b>|<b>-O</b> <i>INDEX</i>|<i>INDEX_RANGE</i>, ...] <br/> [[<b>!</b>] <b>--perm</b> [<b>/-</b>] <i>MODE</i>] [[<b>!</b>] <b>--pool</b> <i>POOL</i>] [<b>--print</b>|<b>-P</b>] <br/> [<b>--print0</b>|<b>-0</b>] [<b>--printf</b> <i>FORMAT</i>] [[<b>!</b>] <b>--projid</b> <i>PROJID</i>|<i>PROJNAME</i>] <br/> [[<b>!</b>] <b>--size</b>|<b>-s</b> [<b>-+</b>]<i>N</i>[<b>KMGTPE</b>]] [<b>--skip</b>|<b>-k]</b> <i>PERCENT</i>] <br/> [[<b>!</b>] <b>--stripe-count</b>|<b>-c</b> [<b>+-</b>]<i>N</i>] <br/> [[<b>!</b>] <b>--stripe-index</b>|<b>-i</b> <i>n</i>, ...] [[<b>!</b>] --stripe-size<b>|</b>-S [<b>+-</b>]<i>N</i>[<b>KMG</b>]] <br/> [[<b>!</b>] <b>--type</b>|<b>-t</b> {<b>bcdflps</b>}] [<b>--threads</b> <i>N</i>] [[<b>!</b>] <b>--uid</b>|<b>-u</b>|<b>--user</b>|<b>-U</b> <i>UNAME</i>|<i>UID</i>] <br/> [[<b>!</b>] <b>--xattr</b> <i>NAME</i>[=<i>VALUE</i>]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs find</b> is similar to the standard <b><a href="/docs/linux/man/1-find/">find</a></b>(1) utility and is used to list files and directories with specific attributes, both regular POSIX attributes such as ownership, timestamps, and size using the same options as <b><a href="/docs/linux/man/1-find/">find</a></b>(1), as well as Lustre-specific attributes such as stripe count and size, OST and MDT location, and composite layout attributes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--atime</b></dt> 
<dd>File was last accessed <i>N</i>*24 hours ago (if no units are given), or <i>N</i>*<b>s</b>econds, <b>m</b>inutes, <b>h</b>ours, <b>d</b>ays, <b>w</b>eeks, or <b>y</b>ears ago within a margin of error of 24h if no unit is specified. Multiple units can be specified, for example <b>8h20m</b> is equivalent to <b>500m</b>. If multiple units are specified, the margin of error is based on the smallest unit used, so <b>-atime 3d</b> has a margin of error of one day, while <b>-atime 72h</b> has a margin of error of one hour. If both <b>-atime +</b><i>OLDER</i> and <b>-atime -</b><i>NEWER</i> are used, then files with atime within the range <i>OLDER</i>-<i>NEWER</i> are matched.</dd> 
<dt><b>--attrs</b></dt> 
<dd>File has ATTRS attribute flags. Supported attributes are (non exhaustive list): Compressed (c), Immutable (i), Append_Only (a), No_Dump (d), Encrypted (E), Automount (M)</dd> 
<dt><b>-b</b>, <b>--blocks</b></dt> 
<dd>Blocks allocated by the file is <i>N</i> 512-byte <b>b</b>locks (if no units are given), or <b>c</b>hars (bytes), <b>K</b>ibi-, <b>M</b>ebi-, <b>G</b>ibi-, <b>T</b>ebi-, <b>P</b>ebi-, or <b>E</b>bi-bytes if that suffix is given.</dd> 
<dt><b>-B</b>, <b>--btime</b>, <b>--Btime</b>, <b>--crtime</b></dt> 
<dd>File was created <i>N</i>*24 hours ago, see <b>--atime</b> for full details and options.</dd> 
<dt><b>-C</b>, <b>--ctime</b></dt> 
<dd>File's status was last changed <i>N</i>*24 hours ago, see <b>--atime</b> for full details and options.</dd> 
<dt><b>--component-count</b>, <b>--comp-count</b></dt> 
<dd>The file has <i>N</i> components in its layout.</dd> 
<dt><b>--component-end</b>, <b>--comp-end</b></dt> 
<dd>The file has component end offset <i>N</i> (in bytes) for any component.</dd> 
<dt><b>--component-flags</b>, <b>--comp-flags</b></dt> 
<dd>The file has components with the specified <i>flag</i> set. If <b>^</b><i>flag</i> is used, print only components not matching <i>flag</i>. Multiple flags can be specified, separated by commas. Valid flag names are:</dd>
</dl> <dl> 
<dt><b>init</b></dt> 
<dd>Component has been initialized (has allocated OST objects).</dd> 
<dt><b>stale</b></dt> 
<dd>Replicated (mirrored) components that do not have up-to-date data. Stale components will not be used for read or write operations, and need to be resynched using <b>lfs mirror resync</b> before they can be accessed again.</dd> 
<dt><b>prefer</b></dt> 
<dd>Replicated (mirrored) components that are preferred for read or write. For example, because they are located on SSD-based OSTs, or are more local on the network to clients.</dd> 
<dt><b>prefrd</b></dt> 
<dd>Replicated (mirrored) components that are preferred for read.</dd> 
<dt><b>prefwr</b></dt> 
<dd>Replicated (mirrored) components that are preferred for write.</dd>
</dl> <dl> 
<dt><b>--component-start</b>, <b>--comp-start</b></dt> 
<dd>The file has component start offset <i>N</i> (in bytes) for any component.</dd> 
<dt><b>--foreign</b></dt> 
<dd>File has a foreign (non-Lustre/free format) layout and is of the given <i>TYPE</i>, if specified. Presently only <b>none</b> or <b>symlink</b> are defined types, though 32-bit numeric types can also be used.</dd> 
<dt><b>-g</b>, <b>--gid</b></dt> 
<dd>File has specified numeric group ID <i>GID</i>.</dd> 
<dt><b>-G</b>, <b>--group</b></dt> 
<dd>File belongs to specified <i>GROUPNAME</i>, or numeric group <i>GID</i>.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-L</b>, <b>--layout</b></dt> 
<dd>File has a layout of the given type, one of:</dd>
</dl> <dl> 
<dt><b>raid0</b></dt> 
<dd>Traditional Lustre RAID-0 striping format.</dd> 
<dt><b>released</b></dt> 
<dd>HSM-archived files that are not resident in the filesystem.</dd> 
<dt><b>mdt</b></dt> 
<dd>Files that have the first data component on an MDT.</dd>
</dl> <dl> 
<dt><b>-l</b>, <b>--lazy</b></dt> 
<dd>Use file size and blocks from MDT, if available, to avoid extra RPCs.</dd> 
<dt><b>--ls</b></dt> 
<dd>Print files in a format similar to '<b>ls -l</b>', showing the inode number, allocated blocks, permissions, link count, owner, group, size, file type, and path. This is equivalent to specifying the <b>´--printf '%i\t%k\t%M\t%n\t%u\t%g\t%s\t%t\t%p </b> option.</dd> 
<dt><b>--links</b></dt> 
<dd>File has <i>N</i> links.</dd> 
<dt><b>--maxdepth</b></dt> 
<dd>Limits find to decend at most <i>N</i> levels of directory tree.</dd> 
<dt><b>--mindepth</b></dt> 
<dd>Starts find at <i>N</i> levels of directory tree.</dd> 
<dt><b>-m</b>, <b>--mdt</b>, <b>--mdt-index</b></dt> 
<dd>File or directory inode is located on the specified MDT(s).</dd> 
<dt><b>-H</b>, <b>--mdt-hash</b></dt> 
<dd>DNE striped directory uses the given filename hashing function, one of:</dd>
</dl> <dl> 
<dt><b>crush</b></dt> 
<dd>The CRUSH consistent hash function, added in Lustre 2.14, minimizes entry migration if the directory stripe count changes during migration.</dd> 
<dt><b>fnv_1a_64</b></dt> 
<dd>The Fowler-Noll-Vo hash function, which is a simple and efficient hash.</dd> 
<dt><b>all_char</b></dt> 
<dd>Simple hash function that sums all of the characters in the filename. This is mostly for testing, or if it is known that filenames will use sequential filenames.</dd>
</dl> <p>This implicitly selects only directories to be matched, like <b>-type d</b> and not other file types.</p>
<dl> 
<dt><b>-T</b>, <b>--mdt-count</b></dt> 
<dd>The DNE striped directory has the given number of MDT shards. This implicitly selects only directories to be matched, like <b>-type d</b> and not other file types.</dd> 
<dt><b>-N</b>, <b>--mirror-count</b></dt> 
<dd>The file has <i>N</i> mirrors in its layout.</dd> 
<dt><b>--mirror-state</b></dt> 
<dd>The file has a state of <i>state.</i> If <b>^</b><i>state</i> is used, print only files not matching <i>state.</i> Only one state can be specified. Valid state name is:</dd>
</dl> <dl> 
<dt><b>ro</b></dt> 
<dd>The mirrored file is in read-only state. All of the mirrors contain the up-to-date data.</dd> 
<dt><b>wp</b></dt> 
<dd>The mirrored file is in a state of being written.</dd> 
<dt><b>sp</b></dt> 
<dd>The mirrored file is in a state of being resynchronized.</dd>
</dl> <dl> 
<dt><b>-M</b>, <b>--mtime</b></dt> 
<dd>File's data was last modified <i>N</i>*24 hours ago, see <b>--atime</b> for full details and options.</dd> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Filename matches the given filename, or regular expression using standard <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) file name regular expressions and wildcards.</dd> 
<dt><b>--newer</b>[<b>XY</b>] <b><i>reference</i></b></dt> 
<dd>Succeeds if timestamp <i>X</i> of the file being considered is newer than timestamp <i>Y</i> of the file <i>reference</i>. The letters <i>X</i> and <i>Y</i> can be any of the following letters:</dd> 
<dt><b>a</b></dt> 
<dd>The access time of the file <i>reference</i></dd> 
<dt><b>b|B</b></dt> 
<dd>The birth time of the file <i>reference</i></dd> 
<dt><b>c</b></dt> 
<dd>The inode status change time of <i>reference</i></dd> 
<dt><b>m</b></dt> 
<dd>The modification time of the file <i>reference</i></dd> 
<dt><b>t</b></dt> 
<dd><i>reference</i> is interpreted directly as a time</dd>
</dl>
<p>Some combinations are invalid; for example, it is invalid for <i>X</i> to be <i>t</i>. Specifying <b>-newer</b> is equivalent to <b>-newermm</b>. When <i>reference</i> is interpreted directly as a time, currently it must be in one of the following formats: &quot;%Y-%m-%d %H:%M:%S&quot;, &quot;%Y-%m-%d %H:%M&quot;, &quot;%Y-%m-%d&quot;, &quot;%H:%M:%S&quot;, &quot;%H:%M&quot;, to represent year, month, day, hour, minute, seconds, with unspecified times at the start of that minute or day, unspecified dates being &quot;today&quot;, and &quot;@%s&quot; or &quot;%s&quot; the seconds since the Unix epoch (see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details of the time formats). Otherwise, it will report an error. If you try to use the birth time of a reference file, and the birth time cannot be determined, a fatal error message results. If you specify a test which refers to the birth time of files being examined, this test will fail for any files where the birth time is unknown.</p>
<dl> 
<dt><b>-O</b>, <b>--ost</b></dt> 
<dd>File has an object on the specified OST(s). The OST names can be specified using the whole OST target name, or just the OST index number, or OST index range like 0-3. If multiple OSTs are given in a comma-separated list, the file may have an object on any of the given OSTs. Specifying multiple OSTs allows scanning the filesystem only once when migrating objects off multiple OSTs for evacuation and replacement using <b>lfs-migrate</b>(1).</dd> 
<dt><b>--perm</b><i> MODE</i></dt> 
<dd>File's permission are exactly <i>MODE</i> (octal or symbolic).</dd> 
<dt><b>--perm</b>/<i>MODE</i></dt> 
<dd>All of the permission bits <i>MODE</i> are set for the file.</dd> 
<dt><b>--perm</b>-<i>MODE</i></dt> 
<dd>Any of the permission bits <i>MODE</i> are set for the file. If no permission bits in <i>MODE</i> are set, this test matches any file.</dd> 
<dt><b>--pool</b></dt> 
<dd>Layout was created with the specified <i>POOL</i> name. For composite files, this may match the pool of any component. <b>-P</b>, <b>--print</b> Prints the file or directory name to standard output if it matches all specified parameters, one file per line with a trailing linefeed. This is the default behaviour for any matching files.</dd> 
<dt><b>-0</b>, <b>--print0</b></dt> 
<dd>Print full file name to standard output if it matches the specified parameters, followed by a NUL character. This is for use together with <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1) with the <b>-0</b> option to handle filenames with embedded spaces or other special characters.</dd> 
<dt><b>--printf</b><i> FORMAT</i></dt> 
<dd>Print <i>FORMAT</i> to standard output for each matching file, interpreting `´ escapes and `%' directives. Unlike <b>--print</b>, the <b>--printf</b> option does not automatically add a newline to the end of the string. The escapes and directives are:</dd>
</dl> <dl> 
<dt><b>\n</b></dt> 
<dd>Newline.</dd> 
<dt><b>\t</b></dt> 
<dd>Horizontal tab.</dd> 
<dt><b>\\</b></dt> 
<dd>A literal backslash.</dd> 
<dt><b>%%</b></dt> 
<dd>A literal percent sign.</dd> 
<dt><b>%a</b></dt> 
<dd>File´s last access time in the format returned by the C `ctime´ function.</dd> 
<dt><b>%A@</b></dt> 
<dd>File´s last access time in seconds since Jan. 1, 1970, 00:00 GMT.</dd> 
<dt><b>%b</b></dt> 
<dd>The amount of disk space used for the file (in 512-byte blocks).</dd> 
<dt><b>%c</b></dt> 
<dd>File´s last status change time in the format returned by the C `ctime´ function.</dd> 
<dt><b>%C@</b></dt> 
<dd>File´s last status change time in seconds since Jan. 1, 1970, 00:00 GMT.</dd> 
<dt><b>%g</b></dt> 
<dd>File´s groupname.</dd> 
<dt><b>%G</b></dt> 
<dd>File´s numeric group ID.</dd> 
<dt><b>%i</b></dt> 
<dd>File´s inode number in decimal.</dd> 
<dt><b>%k</b></dt> 
<dd>The amount of storage space allocated for this file in 1K blocks.</dd> 
<dt><b>%m</b></dt> 
<dd>File permission bits (in octal).</dd> 
<dt><b>%M</b></dt> 
<dd>File permissions (rwx format)</dd> 
<dt><b>%n</b></dt> 
<dd>Number of hard links to file.</dd> 
<dt><b>%p</b></dt> 
<dd>File's pathname name.</dd> 
<dt><b>%s</b></dt> 
<dd>File size in bytes.</dd> 
<dt><b>%t</b></dt> 
<dd>File´s last modification time in the format returned by the C `ctime´ function.</dd> 
<dt><b>%T@</b></dt> 
<dd>File´s last modification time in seconds since Jan. 1, 1970, 00:00 GMT.</dd> 
<dt><b>%u</b></dt> 
<dd>File's username.</dd> 
<dt><b>%U</b></dt> 
<dd>File's numeric user ID.</dd> 
<dt><b>%w</b></dt> 
<dd>File´s birth time in the format returned by the C `ctime´ function.</dd> 
<dt><b>%W@</b></dt> 
<dd>File´s birth time in seconds since Jan. 1, 1970, 00:00 GMT.</dd> 
<dt><b>%y</b></dt> 
<dd>File's type (f=file, d=directory, p=pipe, b=block device, c=character device, s=socket l=symbolic link)</dd> 
<dt>Lustre-specific information about a file can be printed using these directives:</dt> 
 
<dt><b>%La</b></dt> 
<dd>Comma-separated list of file's named attribute flags in short form (letter), or hex value of any unknown attributes.</dd>
</dl> <dl> 
<dt><b>%LA</b></dt> 
<dd>Comma-separated list of file's named attribute flags, or hex value of any unknown attributes.</dd>
</dl><dl> 
<dt><b>%Lc</b></dt> 
<dd>File or directory stripe count. For a composite file, this is the stripe count of the last instantiated component.</dd> 
<dt><b>%LF</b></dt> 
<dd>File Identifier (FID) associated with the file.</dd> 
<dt><b>%Lh</b></dt> 
<dd>Directory's hash type (or `none´ for an unstriped directory).</dd> 
<dt><b>%Li</b></dt> 
<dd>File´s starting OST index (or starting MDT index for a directory). For a composite file, this is the starting OST index of the last instantiated component.</dd> 
<dt><b>%Lo</b></dt> 
<dd>List of all OST/MDT indices associated with a file or directory.</dd> 
<dt><b>%Lp</b></dt> 
<dd>File´s OST pool name. For a composite file, this is the pool associated with the last instantiated component. (NOTE: This can also be used for directories, but since MDT pools are not currently implemented, nothing will be printed.)</dd> 
<dt><b>%LP</b></dt> 
<dd>Numeric project ID assigned to the file or directory.</dd> 
<dt><b>%LS</b></dt> 
<dd>File's stripe size. For a composite file, this is the stripe size of the last instantiated component.</dd> 
<dt><b>--projid</b></dt> 
<dd>File belongs to the project specified by <i>PROJID</i> or <i>PROJNAME</i>. A username or group name can be used in place of a project name by specifying <b>u:</b><i>USERNAME</i> or <b>user:</b><i>USERNAME</i> or <b>g:</b><i>GROUPNAME</i> or <b>group:</b><i>GROUPNAME</i> respectively, though this name will not be shown in place of the numeric ID.</dd> 
<dt><b>-s</b>, <b>--size</b></dt> 
<dd>File size is <i>N</i> 512-byte blocks (if no unit is given), or <i>N</i> <b>c</b>hars (bytes), <b>K</b>ibi-, <b>M</b>ebi-, <b>G</b>ibi-, <b>T</b>ebi-, <b>P</b>ebi-, or <b>E</b>bi-bytes if a suffix is given.</dd> 
<dt><b>-k</b>, <b>--skip</b></dt> 
<dd>Skip <i>PERCENT</i> of the total files that match the other filters. This is useful together with <b>lfs-migrate</b>(1) to allow processing only a fraction of the files to rebalance files when new OSTs are added to the filesystem.</dd> 
<dt><b>-c</b>, <b>--stripe-count</b></dt> 
<dd>File has <i>N</i> stripes allocated. For composite files, this matches the stripe count of the last initialized component.</dd> 
<dt><b>-i</b>, <b>--stripe-index</b></dt> 
<dd>File has stripe on OST index <i>N</i>. Multiple OST indices can be specified in a comma-separated list, which indicates that the file has a stripe on <b>any</b> of the specified OSTs. This allows a single namespace scan for files on multiple different OSTs, if there are multiple OSTs that are being replaced.</dd> 
<dt><b>-S</b>, <b>--stripe-size</b></dt> 
<dd>Stripe size is <i>N</i> bytes, or <b>K</b>ibi-, <b>M</b>ebi-, <b>G</b>ibi-, <b>T</b>ebi-, <b>P</b>ebi-, or <b>E</b>bi-abytes if a suffix is given. For composite files, this matches the stripe size of the last initialized non-extension component.</dd> 
<dt><b>-z</b>, <b>--extension-size</b>, <b>--ext-size</b></dt> 
<dd>Extension size is <i>N bytes, or</i> <b>K</b>ibi-, <b>M</b>ebi-, <b>G</b>ibi-, <b>T</b>ebi-, <b>P</b>ebi-, or <b>E</b>bi-bytes if a suffix is given. For composite files, this matches the extension size of any extension component.</dd> 
<dt><b>-t</b>, <b>--type</b></dt> 
<dd>File has type: <b>b</b>lock, <b>c</b>haracter, <b>d</b>irectory, <b>f</b>ile, <b>p</b>ipe, sym<b>l</b>ink, or <b>s</b>ocket.</dd> 
<dt><b>--threads</b><i> N</i></dt> 
<dd>Use <i>N</i> threads for parallel directory traversal. If not specified, the default thread count is calculated as min(MDT_COUNT * 4, CPU_COUNT / 2), where CPU_COUNT is the total number of CPUs configured for Lustre. This allows faster scanning of large directory trees by processing multiple directories concurrently while respecting the available CPU resources.</dd> 
<dt><b>-u</b>, <b>--uid</b></dt> 
<dd>File has specified numeric user ID <i>UID</i>.</dd> 
<dt><b>-U</b>, <b>--user</b></dt> 
<dd>File owned by specified <i>USERNAME</i>, or numeric user <i>UID</i>.</dd> 
<dt><b>--xattr</b><i>NAME[</i><b>=</b><i>VALUE</i><b>]</b></dt> 
<dd>File has an extended attribute with name matching the regular expression (<b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)) <i>NAME</i>, and optionally value matching the regular expression <i>VALUE</i>. The regular expressions must match the complete attribute names and values, and not just a substring. This option may be specified multiple times, and the file must match all provided arguments.</dd>
</dl> <h2>NOTES</h2>
<p>Specifying <b>!</b> before an option negates its meaning (<i>files NOT matching the parameter</i>). Using <b>+</b> before a numeric value means 'more than <i>N</i>', while <b>-</b> before a numeric value means 'less than <i>N</i>'. If neither is used, it means 'equal to <i>N</i>', within the bounds of the unit specified (if any).</p>
<p>Numeric suffixes are in binary SI (power-of-two) units.</p>
<p>For compatibility with <b><a href="/docs/linux/man/1-find/">find</a></b>(1) it is possible to specify long options with either a single or double leading dash.</p>
<p>The order of parameters does not affect how the files are matched. <b>lfs find</b> will first scan the directory for any specified filename, and then fetch MDT inode attributes for each matching filename. If it can make a positive or negative decision for a file based only on the MDT attributes (e.g. newer than specified time, user/group/project ID) it will not fetch the OST object attributes for that file.</p> <h2>BASH COMPLETION</h2>
<p>The <b>lfs find</b> command supports <b>bash-completion</b>(1) for tab completion of option names and in some cases their arguments, with proper package installation and supporing shell usage. This can simplify usage when specifying complex search commands.</p>
<p>To list mountpoints, type '<b>lfs find TAB</b>'. To list long options (more descriptive and easily understood) type '<b>--TAB</b>', and to list short options type '<b>-TAB</b>'. Some arguments also allow context-specific completion to the command-line option, for example generating a list of OST devices for the <b>-ost</b> option, or a list of OST pools for the <b>-pool</b> option.</p> <h2>BUGS</h2>
<p>The <b>lfs find</b> command isn't as comprehensive as <b><a href="/docs/linux/man/1-find/">find</a></b>(1). In particular, it doesn't support complex boolean expressions with <b>-o</b> (logical OR), only logical AND of most expressions. The parameter ordering does not affect how the files are matched. Specifying multiple identical options generally clobbers the earlier option (e.g. it is not possible to specify a range of stripe counts or multiple pools).</p> <h2>EXAMPLES</h2>
<p>Efficiently lists all files in a given directory and its subdirectories, without fetching any file attributes:</p> <pre><b># lfs find /mnt/lustre</b></pre> 
<p>Prints a formatted find string, listing the username, access mode and inode number:</p> <pre><b># lfs find /mnt/lustre -printf %u %M %i 0</b></pre> 
<p>Recursively list all regular files in given directory more than 30 days old:</p> <pre><b># lfs find /mnt/lustre -mtime +30 -type f -print</b></pre> 
<p>Recursively find all files in <b>test</b> that have objects on OST0002 or OST0003 and migrate them to other OSTs. See <b>lfs-migrate</b>(1) for more details:</p> <pre><b># lfs find /mnt/lustre/test -o OST0002,OST0003 -print0 | lfs migrate -0</b></pre> 
<p>Recursively list all files ending with <b>.mpg</b> that have more than 3 components:</p> <pre><b># lfs find -name *.mpg --component-count +3 /mnt/lustre</b></pre> 
<p>Recursively list all files that have at least one component with both 'init' and 'prefer' flags set, and doesn't have flag 'stale' set:</p> <pre><b># lfs find --component-flags=init,prefer,^stale /mnt/lustre</b></pre> 
<p>Recursively list all mirrored files that have more than 2 mirrors:</p> <pre><b># lfs find --mirror-count +2 /mnt/lustre</b></pre> 
<p>Recursively list all out-of-sync mirrored files:</p> <pre><b># lfs find ! --mirror-state=ro /mnt/lustre</b></pre> 
<p>Recursively list all but foreign files/dirs of <b>symlink</b> type:</p> <pre><b># lfs find ! --foreign=symlink /mnt/lustre</b></pre> 
<p>Recursively list all files with the specified &quot;user.job&quot; extended attribute:</p> <pre><b># lfs find -xattr user.job=202310.* /mnt/lustre</b></pre> 
<p>Recursively list all files in /var/www that have any SELinux extended attribute, but that do NOT have an SELinux extended attribute with a value containing &quot;httpd&quot;:</p> <pre><b># lfs find -xattr security.selinux ! -xattr security.selinux=.*httpd.* /var/www</b></pre> 
<p>Recursively list all files in a directory with detailed information in a format similar to 'ls -l':</p> <pre><b># lfs find /mnt/lustre --ls</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lfs find</b> is part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-getdirstripe</b>(1), <b>lfs-getstripe</b>(1), <b>lfs-migrate</b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5), <b>lustre</b>(7), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)</p>
