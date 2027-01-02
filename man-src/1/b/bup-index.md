---
title: "bup-index(1)"
name: "bup-index"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-index/"
description: "bup-index – print and/or update the bup filesystem index"
---

<p>bup-index – print and/or update the bup filesystem index</p> <h2>SYNOPSIS</h2>
<pre><code>bup index &lt;-p|-m|-s|-u|--clear|--check&gt; [-H] [-l] [-x] [--fake-valid] [--no-check-device] [--fake-invalid] [-f indexfile] [--exclude path] [--exclude-from filename] [--exclude-rx pattern] [--exclude-rx-from filename] [-v] &lt;paths...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup index manipulates the filesystem index, which is a cache of absolute paths and their metadata (attributes, SHA-1 hashes, etc.). The bup index is similar in function to the <a href="/docs/linux/man/1-git/">git</a>(1) index, and the default index can be found in $BUP_DIR/bupindex.</p>
<p>Creating a backup in bup consists of two steps: updating the index with bup index, then actually backing up the files (or a subset of the files) with bup save. The separation exists for these reasons:</p>
<dl> 
<dt>1.</dt> 
<dd>There is more than one way to generate a list of files that need to be backed up. For example, you might want to use <a href="/docs/linux/man/7-inotify/">inotify</a>(7) or dnotify(7).</dd> 
<dt>2.</dt> 
<dd>Even if you back up files to multiple destinations (for added redundancy), the file names, attributes, and hashes will be the same each time. Thus, you can save the trouble of repeatedly re-generating the list of files for each backup set.</dd> 
<dt>3.</dt> 
<dd>You may want to use the data tracked by bup index for other purposes (such as speeding up other programs that need the same information).</dd>
</dl> <h2>NOTES</h2>
<p>At the moment, bup will ignore Linux attributes (cf. <a href="/docs/linux/man/1-chattr/">chattr</a>(1) and <a href="/docs/linux/man/1-lsattr/">lsattr</a>(1)) on some systems (any big-endian systems where sizeof(long) &lt; sizeof(int)). This is because the Linux kernel and FUSE currently disagree over the type of the attr system call arguments, and so on big-endian systems there’s no way to get the results without the risk of stack corruption (http://lwn.net/Articles/575846/). In these situations, bup will print a warning the first time Linux attrs are relevant during any index/save/restore operation.</p>
<p>bup makes accommodations for the expected “worst-case” filesystem timestamp resolution – currently one second; examples include VFAT, ext2, ext3, small ext4, etc. Since bup cannot know the filesystem timestamp resolution, and could be traversing multiple filesystems during any given run, it always assumes that the resolution may be no better than one second.</p>
<p>As a practical matter, this means that index updates are a bit imprecise, and so bup save may occasionally record filesystem changes that you didn’t expect. That’s because, during an index update, if bup encounters a path whose actual timestamps are more recent than one second before the update started, bup will set the index timestamps for that path (mtime and ctime) to exactly one second before the run, – effectively capping those values.</p>
<p>This ensures that no subsequent changes to those paths can result in timestamps that are identical to those in the index. If that were possible, bup could overlook the modifications.</p>
<p>You can see the effect of this behavior in this example (assume that less than one second elapses between the initial file creation and first index run):</p>
<dl> 
 
<dd> <pre>$ touch src/1 src/2
# A &quot;sleep 1&quot; here would avoid the unexpected save.
$ bup index src
$ bup save -n src src  # Saves 1 and 2.
$ date &gt; src/1
$ bup index src
$ date &gt; src/2         # Not indexed.
$ bup save -n src src  # But src/2 is saved anyway.
    </pre> </dd>
</dl>
<p>Strictly speaking, bup should not notice the change to src/2, but it does, due to the accommodations described above.</p> <h2>MODES</h2>
<dl> 
<dt>-u, --update</dt> 
<dd>recursively update the index for the given paths and their descendants. One or more paths must be specified, and if a path ends with a symbolic link, the link itself will be indexed, not the target. If no mode option is given, --update is the default, and paths may be excluded by the --exclude, --exclude-rx, and --one-file-system options.</dd> 
<dt>-p, --print</dt> 
<dd>print the contents of the index. If paths are given, shows the given entries and their descendants. If no paths are given, shows the entries starting at the current working directory (.).</dd> 
<dt>-m, --modified</dt> 
<dd>prints only files which are marked as modified (ie. changed since the most recent backup) in the index. Implies -p.</dd> 
<dt>-s, --status</dt> 
<dd>prepend a status code (A, M, D, or space) before each path. Implies -p. The codes mean, respectively, that a file is marked in the index as added, modified, deleted, or unchanged since the last backup.</dd> 
<dt>--check</dt> 
<dd>carefully check index file integrity before and after updating. Mostly useful for automated tests.</dd> 
<dt>--clear</dt> 
<dd>clear the default index.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-H, --hash</dt> 
<dd>for each file printed, prepend the most recently recorded hash code. The hash code is normally generated by bup save. For objects which have not yet been backed up, the hash code will be 0000000000000000000000000000000000000000. Note that the hash code is printed even if the file is known to be modified or deleted in the index (ie. the file on the filesystem no longer matches the recorded hash). If this is a problem for you, use --status.</dd> 
<dt>-l, --long</dt> 
<dd>print more information about each file, in a similar format to the -l option to <a href="/docs/linux/man/1-ls/">ls</a>(1).</dd> 
<dt>-x, --xdev, --one-file-system</dt> 
<dd>don’t cross filesystem boundaries when traversing the filesystem – though as with tar and rsync, the mount points themselves will still be indexed. Only applicable if you’re using -u.</dd> 
<dt>--fake-valid</dt> 
<dd>mark specified paths as up-to-date even if they aren’t. This can be useful for testing, or to avoid unnecessarily backing up files that you know are boring.</dd> 
<dt>--fake-invalid</dt> 
<dd>mark specified paths as not up-to-date, forcing the next “bup save” run to re-check their contents.</dd> 
<dt>-f, --indexfile=<i>indexfile</i></dt> 
<dd>use a different index filename instead of $BUP_DIR/bupindex.</dd> 
<dt>--exclude=<i>path</i></dt> 
<dd>exclude <i>path</i> from the backup (may be repeated).</dd> 
<dt>--exclude-from=<i>filename</i></dt> 
<dd>read –exclude paths from <i>filename</i>, one path per-line (may be repeated). Ignore completely empty lines.</dd> 
<dt>--exclude-rx=<i>pattern</i></dt> 
<dd>exclude any path matching <i>pattern</i>, which must be a Python regular expression (http://docs.python.org/library/re.html). The pattern will be compared against the full path, without anchoring, so “x/y” will match “ox/yard” or “box/yards”. To exclude the contents of /tmp, but not the directory itself, use “^/tmp/.”. (may be repeated)</dd>
</dl> <p>Examples:</p>
<ul> <li>`/foo$' - exclude any file named foo</li> <li>`/foo/$' - exclude any directory named foo</li> <li>`/foo/.' - exclude the content of any directory named foo</li> <li>`^/tmp/.' - exclude root-level /tmp’s content, but not /tmp itself</li>
</ul> <dl> 
<dt>--exclude-rx-from=<i>filename</i></dt> 
<dd>read –exclude-rx patterns from <i>filename</i>, one pattern per-line (may be repeated). Ignore completely empty lines.</dd> 
<dt>--no-check-device</dt> 
<dd>don’t mark an entry invalid if the device number (<a href="/docs/linux/man/2-stat/">stat</a>(2) st_dev) changes. This can be useful when indexing remote, automounted, or snapshot filesystems (LVM, Btrfs, etc.), where the device number isn’t fixed.</dd> 
<dt>-v, --verbose</dt> 
<dd>increase log output during update (can be used more than once). With one -v, print each directory as it is updated; with two -v, print each file too.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>bup index -vux /etc /var /usr
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-save(1), bup-drecurse(1), bup-on(1)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
