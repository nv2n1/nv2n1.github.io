---
title: "dupemap(1)"
name: "dupemap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dupemap/"
description: "dupemap – Creates a database of file checksums and uses it to eliminate duplicates"
---

<p>dupemap – Creates a database of file checksums and uses it to eliminate duplicates</p> <h2>SYNOPSIS</h2>
<pre><code>dupemap [ options ] [ -d database ] operation path...</code></pre><h2>DESCRIPTION</h2>
<p><b>dupemap</b> recursively scans each <i>path</i> to find checksums of file contents. Directories are searched through in no particular order. Its actions depend on whether the <b>-d</b> option is given, and on the <i>operation</i> parameter, which must be a comma-seperated list of <b>scan</b>, <b>report</b>, <b>delete</b>:</p> <h3>Without <b>-d</b></h3>
<p><b>dupemap</b> will take action when it sees the same checksum repeated more than once, i.e. it simply finds duplicates recursively. The action depends on <i>operation</i>:</p>
<dl> 
<dt><b>report</b></dt> 
<dd>Report what files are encountered more than once, printing their names to standard output.</dd> 
<dt><b>delete</b>[<b>,report</b>]</dt> 
<dd>Delete files that are encountered more than once. Print their names if <b>report</b> is also given. <p><i>WARNING:</i> use the <b>report</b> operation first to see what will be deleted.</p> <p><i>WARNING:</i> You are advised to make a backup of the target first, e.g. with &quot;cp -al&quot; (for GNU cp) to create hard links recursively.</p> </dd>
</dl> <h3>With <b>-d</b></h3>
<p>The <i>database</i> argument to <b>-d</b> will denote a database file (see the &quot;DATABASE&quot; section in this manual for details) to read from or write to. In this mode, the <b>scan</b> operation should be run on one <i>path</i>, followed by the <b>report</b> or <b>delete</b> operation on another (<i>not the same!</i>) <i>path</i>.</p>
<dl> 
<dt><b>scan</b></dt> 
<dd>Add the checksum of each file to <i>database</i>. This operation must be run initially to create the database. To start over, you must manually delete the database file(s) (see the &quot;DATABASE&quot; section).</dd> 
<dt><b>report</b></dt> 
<dd>Print each file name if its checksum is found in <i>database</i>.</dd> 
<dt><b>delete</b>[<b>,report</b>]</dt> 
<dd>Delete each file if its checksum is found in <i>database</i>. If <b>report</b> is also present, print the name of each deleted file. <p><i>WARNING:</i> if you run <b>dupemap delete</b> on the same <i>path</i> you just ran <b>dupemap scan</b> on, it will <i>delete every file!</i> The idea of these options is to scan one <i>path</i> and delete files in a second <i>path</i>.</p> <p><i>WARNING:</i> use the <b>report</b> operation first to see what will be deleted.</p> <p><i>WARNING:</i> You are advised to make a backup of the target first, e.g. with &quot;cp -al&quot; (for GNU cp) to create hard links recursively.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>database</i></dt> 
<dd>Use <i>database</i> as an on-disk database to read from or write to. See the &quot;DESCRIPTION&quot; section above about how this influences the operation of <b>dupemap</b>.</dd> 
<dt><b>-I</b> <i>file</i></dt> 
<dd>Reads input files from <i>file</i> in addition to those listed on the command line. If <i>file</i> is &quot;-&quot;, read from standard input. Each line will be interpreted as a file name. <p>The paths given here will NOT be scanned recursively. Directories will be ignored and symlinks will be followed.</p> </dd> 
<dt><b>-m</b> <i>minsize</i></dt> 
<dd>Ignore files below this size.</dd> 
<dt><b>-M</b> <i>maxsize</i></dt> 
<dd>Ignore files above this size.</dd>
</dl> <h2>USAGE</h2> <h3>General usage</h3>
<p>The easiest operations to understand is when the <b>-d</b> option is not given. To delete all duplicate files in <i>/tmp/recovered-files</i>, do:</p>

<pre>    $ dupemap delete /tmp/recovered-files
</pre>
<p>Often, <b>dupemap scan</b> is run to produce a checksum database of all files in a directory tree. Then <b>dupemap delete</b> is run on another directory, possibly following <b>dupemap report</b>. For example, to delete all files in <i>/tmp/recovered-files</i> that already exist in <i></i><i>$HOME</i><i></i>, do this:</p>

<pre>    $ dupemap -d homedir.map scan $HOME
    $ dupemap -d homedir.map delete,report /tmp/recovered-files
</pre> <h3>Usage with magicrescue</h3>
<p>The main application for <b>dupemap</b> is to take some pain out of performing undelete operations with <b>magicrescue</b>(1). The reason is that <b>magicrescue</b> will extract every single file of the specified type on the block device, so undeleting files requires you to find a few files out of hundreds, which can take a long time if done manually. What we want to do is to only extract the documents that don't exist on the file system already.</p>
<p>In the following scenario, you have accidentally deleted some important Word documents in Windows. If this were a real-world scenario, then by all means use The Sleuth Kit. However, <b>magicrescue</b> will work even when the directory entries were overwritten, i.e. more files were stored in the same folder later.</p>
<p>You boot into Linux and change to a directory with lots of space. Mount the Windows partition, preferably read-only (especially with NTFS), and create the directories we will use.</p>

<pre>    $ mount -o ro /dev/hda1 /mnt/windows
    $ mkdir healthy_docs rescued_docs
</pre>
<p>Extract all the healthy Word documents with <b>magicrescue</b> and build a database of their checksums. It may seem a little redundant to send all the documents through <b>magicrescue</b> first, but the reason is that this process may modify them (e.g. stripping trailing garbage), and therefore their checksum will not be the same as the original documents. Also, it will find documents embedded inside other files, such as uncompressed zip archives or files with the wrong extension.</p>

<pre>    $ find /mnt/windows -type f \
      |magicrescue -I- -r msoffice -d healthy_docs
    $ dupemap -d healthy_docs.map scan healthy_docs
    $ rm -rf healthy_docs
</pre>
<p>Now rescue all &quot;msoffice&quot; documents from the block device and get rid of everything that's not a *.doc.</p>

<pre>    $ magicrescue -Mo -r msoffice -d rescued_docs /dev/hda1 \
      |grep -v '\.doc$'|xargs rm -f
</pre>
<p>Remove all the rescued documents that also appear on the file system, and remove duplicates.</p>

<pre>    $ dupemap -d healthy_docs.map delete,report rescued_docs
    $ dupemap delete,report rescued_docs
</pre>
<p>The <i>rescued_docs</i> folder should now contain only a few files. This will be the undeleted files and some documents that were not stored in contiguous blocks (use that defragger ;-)).</p> <h3>Usage with fsck</h3>
<p>In this scenario (based on a true story), you have a hard disk that's gone bad. You have managed to <i>dd</i> about 80% of the contents into the file <i>diskimage</i>, and you have an old backup from a few months ago. The disk is using reiserfs on Linux.</p>
<p>First, use fsck to make the file system usable again. It will find many nameless files and put them in <i>lost+found</i>. You need to make sure there is some free space on the disk image, so fsck has something to work with.</p>

<pre>    $ cp diskimage diskimage.bak
    $ dd if=/dev/zero bs=1M count=2048 &gt;&gt; diskimage
    $ reiserfsck --rebuild-tree diskimage
    $ mount -o loop diskimage /mnt
    $ ls /mnt/lost+found
    (tons of files)
</pre>
<p>Our strategy will be to restore the system with the old backup as a base and merge the two other sets of files (<i>/mnt/lost+found</i> and <i>/mnt</i>) into the backup after eliminating duplicates. Therefore we create a checksum database of the directory we have unpacked the backup in.</p>

<pre>    $ dupemap -d backup.map scan ~/backup
</pre>
<p>Next, we eliminate all the files from the rescued image that are also present in the backup.</p>

<pre>    $ dupemap -d backup.map delete,report /mnt
</pre>
<p>We also want to remove duplicates from <i>lost+found</i>, and we want to get rid of any files that are also present in the other directories in <i>/mnt</i>.</p>

<pre>    $ dupemap delete,report /mnt/lost+found
    $ ls /mnt|grep -v lost+found|xargs dupemap -d mnt.map scan
    $ dupemap -d mnt.map delete,report /mnt/lost+found
</pre>
<p>This should leave only the files in <i>/mnt</i> that have changed since the last backup or got corrupted. Particularly, the contents of <i>/mnt/lost+found</i> should now be reduced enough to manually sort through them (or perhaps use <b>magicsort</b>(1)).</p> <h3>Primitive intrusion detection</h3>
<p>You can use <b>dupemap</b> to see what files change on your system. This is one of the more exotic uses, and it's only included for inspiration.</p>
<p>First, you map the whole file system.</p>

<pre>    $ dupemap -d old.map scan /
</pre>
<p>Then you come back a few days/weeks later and run <b>dupemap report</b>. This will give you a view of what <i>has not</i> changed. To see what <i>has</i> changed, you need a list of the whole file system. You can get this list along with preparing a new map easily. Both lists need to be sorted to be compared.</p>

<pre>    $ dupemap -d old.map report /|sort &gt; unchanged_files
    $ dupemap -d current.map scan /|sort &gt; current_files
</pre>
<p>All that's left to do is comparing these files and preparing for next week. This assumes that the dbm appends the &quot;.db&quot; extension to database files.</p>

<pre>    $ diff unchanged_files current_files &gt; changed_files
    $ mv current.map.db old.map.db
</pre> <h2>DATABASE</h2>
<p>The actual database file(s) written by <b>dupecheck</b> will have some relation to the <i>database</i> argument, but most implementations append an extension. For example, Berkeley DB names the files <i>database</i><b>.db</b>, while Solaris and GDBM creates both a <i>database</i><b>.dir</b> and <i>database</i><b>.pag</b> file.</p>
<p><b>dupecheck</b> depends on a database library for storing the checksums. It currently requires the POSIX-standardized <b>ndbm</b> library, which must be present on XSI-compliant UNIXes. Implementations are not required to handle hash key collisions, and a failure to do that could make <b>dupecheck</b> delete too many files. I haven't heard of such an implementation, though.</p>
<p>The current checksum algorithm is the file's CRC32 combined with its size. Both values are stored in native byte order, and because of varying type sizes the database is <i>not</i> portable across architectures, compilers and operating systems.</p> <h2>SEE ALSO</h2>
<p><b>magicrescue</b>(1), <b>weeder</b>(1)</p>
<p>This tool does the same thing <b>weeder</b> does, except that <b>weeder</b> cannot seem to handle many files without crashing, and it has no largefile support.</p> <h2>BUGS</h2>
<p>There is a tiny chance that two different files can have the same checksum and size. The probability of this happening is around 1 to 10^14, and since <b>dupemap</b> is part of the Magic Rescue package, which deals with disaster recovery, that chance becomes an insignificant part of the game. You should consider this if you apply <b>dupemap</b> to other applications, especially if they are security-related (see next paragraph).</p>
<p>It is possible to craft a file to have a known CRC32. You need to keep this in mind if you use <b>dupemap</b> on untrusted data. A solution to this could be to implement an option for using MD5 checksums instead.</p> <h2>AUTHOR</h2>
<p>Jonas Jensen &lt;jbj@knef.dk&gt;</p> <h2>LATEST VERSION</h2>
<p>This tool is part of Magic Rescue. You can find the latest version at &lt;https://github.com/jbj/magicrescue&gt;</p>
