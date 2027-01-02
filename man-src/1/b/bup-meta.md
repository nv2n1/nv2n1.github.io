---
title: "bup-meta(1)"
name: "bup-meta"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-meta/"
description: "bup-meta – create or extract a metadata archive"
---

<p>bup-meta – create or extract a metadata archive</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>bup meta --create</dt> 
<dd>[-R] [-v] [-q] [--no-symlinks] [--no-paths] [-f <i>file</i>] &lt;<i>paths</i>...&gt;</dd> 
<dt>bup meta --list</dt> 
<dd>[-v] [-q] [-f <i>file</i>]</dd> 
<dt>bup meta --extract</dt> 
<dd>[-v] [-q] [--numeric-ids] [--no-symlinks] [-f <i>file</i>]</dd> 
<dt>bup meta --start-extract</dt> 
<dd>[-v] [-q] [--numeric-ids] [--no-symlinks] [-f <i>file</i>]</dd> 
<dt>bup meta --finish-extract</dt> 
<dd>[-v] [-q] [--numeric-ids] [-f <i>file</i>]</dd> 
<dt>bup meta --edit</dt> 
<dd>[--set-uid <i>uid</i> | --set-gid <i>gid</i> | --set-user <i>user</i> | --set-group <i>group</i> | ...] &lt;<i>paths</i>...&gt;</dd>
</dl><h2>DESCRIPTION</h2>
<p>bup meta creates, extracts, or otherwise manipulates metadata archives. A metadata archive contains the metadata information (timestamps, ownership, access permissions, etc.) for a set of filesystem paths.</p>
<p>See bup-restore(1) for a description of the way ownership metadata is restored.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c, --create</dt> 
<dd>Create a metadata archive for the specified <i>path</i>s. Write the archive to standard output unless --file is specified.</dd> 
<dt>-t, --list</dt> 
<dd>Display information about the metadata in an archive. Read the archive from standard input unless --file is specified.</dd> 
<dt>-x, --extract</dt> 
<dd>Extract a metadata archive. Conceptually, perform --start-extract followed by --finish-extract. Read the archive from standard input unless --file is specified.</dd> 
<dt>--start-extract</dt> 
<dd>Build a filesystem tree matching the paths stored in a metadata archive. By itself, this command does not produce a full restoration of the metadata. For a full restoration, this command must be followed by a call to --finish-extract. Once this command has finished, all of the normal files described by the metadata will exist and be empty. Restoring the data in those files, and then calling --finish-extract should restore the original tree. The archive will be read from standard input unless --file is specified.</dd> 
<dt>--finish-extract</dt> 
<dd>Finish applying the metadata stored in an archive to the filesystem. Normally, this command should follow a call to --start-extract. The archive will be read from standard input unless --file is specified.</dd> 
<dt>--edit</dt> 
<dd>Edit metadata archives. The result will be written to standard output unless --file is specified.</dd> 
<dt>-f, --file=<i>filename</i></dt> 
<dd>Read the metadata archive from <i>filename</i> or write it to <i>filename</i> as appropriate. If <i>filename</i> is “-”, then read from standard input or write to standard output.</dd> 
<dt>-R, --recurse</dt> 
<dd>Recursively descend into subdirectories during --create.</dd> 
<dt>--xdev, --one-file-system</dt> 
<dd>don’t cross filesystem boundaries – though as with tar and rsync, the mount points themselves will still be handled.</dd> 
<dt>--numeric-ids</dt> 
<dd>Apply numeric IDs (user, group, etc.) rather than names during --extract or --finish-extract.</dd> 
<dt>--symlinks</dt> 
<dd>Record symbolic link targets when creating an archive, or restore symbolic links when extracting an archive (during --extract or --start-extract). This option is enabled by default. Specify --no-symlinks to disable it.</dd> 
<dt>--paths</dt> 
<dd>Record pathnames when creating an archive. This option is enabled by default. Specify --no-paths to disable it.</dd> 
<dt>--set-uid=<i>uid</i></dt> 
<dd>Set the metadata uid to the integer <i>uid</i> during --edit.</dd> 
<dt>--set-gid=<i>gid</i></dt> 
<dd>Set the metadata gid to the integer <i>gid</i> during --edit.</dd> 
<dt>--set-user=<i>user</i></dt> 
<dd>Set the metadata user to <i>user</i> during --edit.</dd> 
<dt>--unset-user</dt> 
<dd>Remove the metadata user during --edit.</dd> 
<dt>--set-group=<i>group</i></dt> 
<dd>Set the metadata user to <i>group</i> during --edit.</dd> 
<dt>--unset-group</dt> 
<dd>Remove the metadata group during --edit.</dd> 
<dt>-v, --verbose</dt> 
<dd>Be more verbose (can be used more than once).</dd> 
<dt>-q, --quiet</dt> 
<dd>Be quiet.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Create a metadata archive for /etc.
$ bup meta -cRf etc.meta /etc
bup: removing leading &quot;/&quot; from &quot;/etc&quot;
# Extract the etc.meta archive (files will be empty).
$ mkdir tmp &amp;&amp; cd tmp
$ bup meta -xf ../etc.meta
$ ls
etc
# Restore /etc completely.
$ mkdir tmp &amp;&amp; cd tmp
$ bup meta --start-extract -f ../etc.meta
...fill in all regular file contents using some other tool...
$ bup meta --finish-extract -f ../etc.meta
# Change user/uid to root.
$ bup meta --edit --set-uid 0 --set-user root \
    src.meta &gt; dest.meta
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Hard links are not handled yet.</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
