---
title: "hfssh(1)"
name: "hfssh"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hfssh/"
description: "hfssh – Tcl interpreter with HFS extensions"
---

<p>hfssh – Tcl interpreter with HFS extensions</p> <h2>SYNOPSIS</h2>
<pre><code>hfssh [script]</code></pre><h2>DESCRIPTION</h2>
<p><b>hfssh</b> is a Tcl interpreter like <a href="/docs/linux/man/1-tclsh/">tclsh</a>(1) but which also implements the following extensions to support manipulation of Macintosh HFS media:</p>
<dl> 
<dt><b>hfs mount</b><i> path [partno]</i></dt> 
<dd>Mounts the indicated HFS partition from the given <i>path</i>. An HFS volume handle is returned, which may be used for further volume commands described below.</dd> 
<dt><b>hfs zero</b><i> path nparts</i></dt> 
<dd>The given <i>path</i> is overwritten with a Macintosh partition structure which can accommodate up to <i>nparts</i> partitions. All space on the medium is initially allocated to an empty partition, from which new partitions can be created using <b>hfs mkpart</b>. The number of blocks in this empty space available for partitioning is returned.</dd> 
<dt><b>hfs mkpart</b><i> path nblocks</i></dt> 
<dd>A new HFS partition is created from the available free space on the specified Macintosh-partitioned medium. The partition is created with a size of <i>nblocks</i>. Any remaining free blocks left in the empty partition space can be further allocated to other new partitions, as long as there are enough partition slots remaining.</dd>
<dd>N.B. When the last remaining partition slot is used, all remaining free space must be allocated to it. It is therefore best to consider this when initially creating the total number of partition slots with <b>hfs zero</b>.</dd></dl>
<dl> 
<dt><b>hfs nparts</b><i> path</i></dt> 
<dd>This command returns the number of HFS partitions which exist on the Macintosh-formatted medium specified by <i>path</i>. If <i>path</i> does not appear to have a Macintosh partition map, or if an error occurs, this command will return -1. Otherwise, it will return a number greater than or equal to 0.</dd> 
<dt><b>hfs format</b><i> path partno vname [bblist]</i></dt> 
<dd>This command creates a new HFS volume by formatting the given <i>path</i> and partition <i>partno</i> and giving it a volume label <i>vname</i>.</dd>
<dd>If it is desired to &quot;spare&quot; some blocks from being used by the volume, a list of &quot;bad block&quot; numbers can be given, relative to the beginning of the partition. The given blocks will be mapped out of use (if possible) and the size of the resulting volume will be decreased.</dd></dl>
<dl> 
<dt><b>hfs flushall</b></dt> 
<dd>All pending changes to all open volumes are flushed immediately. This is useful to do periodically to avoid accidental loss of data when volumes are open for long periods of time.</dd> 
<dt><b>hfs chartrans</b><i> fromset toset string</i></dt> 
<dd>This command translates the given <i>string</i> from the <i>fromset</i> character set to the <i>toset</i> set. Both <i>fromset</i> and <i>toset</i> can be one of <b>latin1</b> (ISO 8859-1) or <b>macroman</b> (MacOS Standard Roman). A new (translated) string is returned.</dd>
<dd>The translation is not necessarily reversible, since the two character sets do not have a complete one-to-one mapping.</dd></dl>
<dl> 
<dt><b>hfs version</b></dt> 
<dd>The current running version of <b>hfsutils</b> is returned.</dd> 
<dt><b>hfs copyright</b></dt> 
<dd>A copyright notice is returned.</dd> 
<dt><b>hfs author</b></dt> 
<dd>The name and email address of the author of <b>hfsutils</b> is returned.</dd> 
<dt><b>hfs license</b></dt> 
<dd>A license statement for <b>hfsutils</b> is returned.</dd> 
<dt><i>vol </i><b>vname</b></dt> 
<dd>The volume name of the given <i>vol</i> handle is returned. This is also the name of the volume's root directory, needed to construct absolute pathnames on the volume.</dd> 
<dt><i>vol </i><b>size</b></dt> 
<dd>A list of two numbers is returned; the first is the total size of the given <i>vol</i> (in bytes), and the second is the number of free bytes that are currently available.</dd> 
<dt><i>vol </i><b>crdate</b></dt> 
<dd>The creation date of the given <i>vol</i> is returned, expressed as a number of seconds since 00:00:00 01-Jan-1970 UTC.</dd> 
<dt><i>vol </i><b>mddate</b></dt> 
<dd>The last modification date of the given <i>vol</i> is returned, expressed as a number of seconds since 00:00:00 01-Jan-1970 UTC.</dd> 
<dt><i>vol </i><b>islocked</b></dt> 
<dd>A boolean value (either 1 or 0) is returned, indicating whether the given <i>vol</i> handle is locked for read-only access. It may be locked because the medium is physically locked through hardware, or because the medium was opened read-only for special reasons (such as another process also has the medium open).</dd> 
<dt><i>vol </i><b>umount</b></dt> 
<dd>The indicated <i>vol</i> is unmounted, flushing any unsaved data to the volume and closing the access path to the medium. The <i>vol</i> handle subsequently becomes invalid for further use.</dd> 
<dt><i>vol </i><b>cwd</b></dt> 
<dd>A numeric value is returned indicating the catalog node ID (CNID) of the current working directory on the given <i>vol</i>. This value can be passed to <i>vol </i><b>dirinfo</b> to learn the directory's name and parent CNID.</dd> 
<dt><i>vol </i><b>path</b></dt> 
<dd>A list of directory names is returned, representing the hierarchy between the root and the current directory. These names can be joined with <i>vol </i><b>sepchar</b> characters (:) to construct an absolute pathname to the current directory.</dd>
<dd>The same information can be acquired by traversing the CNIDs from the current directory to the root using <i>vol</i> <b>dirinfo</b>. (The root directory always has a CNID of 2.)</dd></dl>
<dl> 
<dt><i>vol </i><b>dir</b><i> [path]</i></dt> 
<dd>A list is returned describing the contents of the given directory <i>path</i> (defaulting to the current directory) on the given <i>vol</i>. Each element of the list describes one entry, and contains a set of attribute/value pairs represented as another list, suitable for assignment to a Tcl array using <b>array set</b>.</dd> 
<dt><i>vol </i><b>flush</b></dt> 
<dd>All pending changes to the given volume are flushed immediately.</dd> 
<dt><i>vol </i><b>sepchar</b></dt> 
<dd>The HFS path separator character &quot;:&quot; is returned.</dd> 
<dt><i>vol </i><b>cd</b><i> path</i></dt> 
 
<dt><i>vol </i><b>chdir</b><i> path</i></dt> 
<dd>The current working directory on the given volume is changed to <i>path</i>, which may be either an absolute or relative path.</dd> 
<dt><i>vol </i><b>dirinfo</b><i> cnid</i></dt> 
<dd>A two-element list describing the directory having the given <i>cnid</i> on the given <i>vol</i> is returned. The first element contains the name of the directory, while the second element contains the CNID of the directory's parent. Two CNID values are special: the root directory of the volume has CNID 2, and the &quot;parent&quot; of the root directory is returned with CNID 1.</dd> 
<dt><i>vol </i><b>open</b><i> path</i></dt> 
<dd>The file on <i>vol</i> having the given <i>path</i> is opened. An HFS file handle is returned, which may be used for further file commands described below.</dd> 
<dt><i>vol </i><b>stat</b><i> path</i></dt> 
<dd>Information about the file or directory having the given <i>path</i> is returned in much the same way as <i>vol </i><b>dir</b> except that only the single argument is described (not its contents).</dd> 
<dt><i>vol </i><b>mkdir</b><i> path</i></dt> 
<dd>A new directory on <i>vol</i> having the given <i>path</i> is created. All of the parent directories leading to <i>path</i> must already exist, but <i>path</i> itself must not.</dd> 
<dt><i>vol </i><b>rmdir</b><i> path</i></dt> 
<dd>The directory on <i>vol</i> with the given <i>path</i> is removed. The directory must be empty.</dd> 
<dt><i>vol </i><b>delete</b><i> path</i></dt> 
<dd>The file on <i>vol</i> with the given <i>path</i> is removed. Both resource and data forks of the file are deleted.</dd> 
<dt><i>vol </i><b>touch</b><i> path</i></dt> 
<dd>The modification time for the file or directory specified by <i>path</i> on the given <i>vol</i> is updated to the current time.</dd> 
<dt><i>vol </i><b>glob</b><i> pattern</i></dt> 
<dd>The given <i>pattern</i> is treated as a list of globbing patterns, each of which may be expanded to the names of files or directories on the given <i>vol</i> according to the globbing rules described in the hfsutils(1) documentation. The resulting pathnames are returned in a (possibly longer) list. If a pattern does not match any file or directory name, it is returned in the resulting list unchanged.</dd> 
<dt><i>vol </i><b>bless</b><i> path</i></dt> 
<dd>The folder named by the given path is &quot;blessed&quot; as the MacOS System Folder. For this to be useful, the folder should contain valid Macintosh System and Finder files.</dd> 
<dt><i>vol </i><b>rename</b><i> oldpath newpath</i></dt> 
<dd>The existing <i>oldpath</i> on the given <i>vol</i> is renamed to <i>newpath</i>, possibly changing its location at the same time. If <i>newpath</i> already exists, it must be a directory, and the item will simply be moved into it keeping the same name. (In the latter case, there must not be another file or directory already with the same name; in no case will another file or directory be overwritten.)</dd> 
<dt><i>vol </i><b>create</b><i> path type creator</i></dt> 
<dd>A new, empty file is created on <i>vol</i> having the given <i>path</i>, and an HFS file handle is returned in the same manner as <i>vol</i> <b>open</b>. The file is given the specified MacOS <i>type</i> and <i>creator</i> codes, which must be 4 character strings.</dd> 
<dt><i>vol </i><b>copy</b><i> srcpath dstvol dstpath</i></dt> 
<dd>The given file <i>srcpath</i> located on <i>vol</i> is copied to <i>dstpath</i> located on <i>dstvol</i> (which may be the same as <i>vol</i>). The file and its attributes are copied verbatim; no translation is performed.</dd> 
<dt><i>vol </i><b>copyin</b><i> mode srcpath dstpath</i></dt> 
<dd>The specified local (UNIX) <i>srcpath</i> is copied into the given <i>vol</i> as a file having the specified (HFS) <i>dstpath</i>. A translation <i>mode</i> must be given as one of <b>macbinary</b>, <b>binhex</b>, <b>text</b>, or <b>raw</b>.</dd> 
<dt><i>vol </i><b>copyout</b><i> mode srcpath dstpath</i></dt> 
<dd>The specified (HFS) <i>srcpath</i> on the given <i>vol</i> is copied out as a local file having the specified (UNIX) <i>dstpath</i>. A translation <i>mode</i> must be given as one of <b>macbinary</b>, <b>binhex</b>, <b>text</b>, or <b>raw</b>.</dd> 
<dt><i>file </i><b>close</b></dt> 
<dd>The indicated <i>file</i> is closed, all pending changes to the file are flushed, and the file handle becomes invalid for any subsequent operation.</dd> 
<dt><i>file </i><b>tell</b></dt> 
<dd>A numeric index is returned indicating the character position within <i>file</i> at which the next read or write operation will occur.</dd> 
<dt><i>file </i><b>stat</b></dt> 
<dd>Information about the given <i>file</i> is returned in much the same way as <i>vol</i> <b>stat</b>.</dd> 
<dt><i>file </i><b>getfork</b></dt> 
<dd>If the given <i>file</i> is currently performing I/O on its data fork, the string &quot;data&quot; is returned. Otherwise, the string &quot;rsrc&quot; is returned. When files are opened, they will default to read/write on their data fork. The current fork may be changed with <i>file</i> <b>setfork</b>.</dd> 
<dt><i>file </i><b>setfork</b><i> fork</i></dt> 
<dd>The current fork of the given <i>file</i> is set to <i>fork</i> (which must be one of <b>data</b> or <b>rsrc</b>), and the current read/write position is reset to the beginning of the file.</dd> 
<dt><i>file </i><b>seek</b><i> pos [from]</i></dt> 
<dd>The character position for the next read or write on <i>file</i> is changed to <i>pos</i>, relative to the indicated <i>from</i> position, which must be one of <b>start</b>, <b>current</b>, or <b>end</b>. The default is to position relative to the <b>start</b> of the file.</dd> 
<dt><i>file </i><b>read</b><i> length</i></dt> 
<dd><i>length</i> bytes are read from the current read/write position in <i>file</i>, and these bytes are returned as a string. This string may be shorter than <i>length</i> in some circumstances, or may even be empty, indicating the end of the file has been reached.</dd> 
<dt><i>file </i><b>write</b><i> string</i></dt> 
<dd>The given <i>string</i> is written to <i>file</i> at the current read/write position. The number of bytes actually written to the file is returned, and may be less than the length of the string in unusual circumstances (such as when the volume is full).</dd>
</dl> <h2>SEE ALSO</h2>
<p>hfsutils(1), hfs(1), <a href="/docs/linux/man/1-tclsh/">tclsh</a>(1)</p> <h2>NOTES</h2>
<p>Precautions are taken to ensure all open files and mounted volumes are cleanly closed and unmounted before exiting the shell, however abnormal termination (e.g. CTRL-C) can circumvent this, potentially leaving volumes in an inconsistent state. Judicious use of <b>hfs flushall</b> may help reduce this risk.</p> <h2>BUGS</h2>
<p>Tcl does not provide a mechanism for manipulating arbitrary binary data. Therefore caution should be used when reading or writing files containing anything other than plain text.</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
