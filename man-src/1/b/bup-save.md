---
title: "bup-save(1)"
name: "bup-save"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-save/"
description: "bup-save – create a new bup backup set"
---

<p>bup-save – create a new bup backup set</p> <h2>SYNOPSIS</h2>
<pre><code>bup save [-r host:path] &lt;-t|-c|-n name&gt; [-#] [-f indexfile] [-v] [-q] [--smaller=maxsize] &lt;paths...&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>bup save saves the contents of the given files or paths into a new backup set and optionally names that backup set.</p>
<p>Note that in order to refer to your backup set later (i.e. for restoration), you must either specify --name (the normal case), or record the tree or commit id printed by --tree or --commit.</p>
<p>Before trying to save files using bup save, you should first update the index using bup index. The reasons for separating the two steps are described in the man page for bup-index(1).</p>
<p>By default, metadata will be saved for every path, and the metadata for any unindexed parent directories of indexed paths will be taken directly from the filesystem. However, if --strip, --strip-path, or --graft is specified, metadata will not be saved for the root directory (<i>/</i>). See bup-restore(1) for more information about the handling of metadata.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-r, --remote=<i>host</i>:<i>path</i></dt> 
<dd>save the backup set to the given remote server. If <i>path</i> is omitted, uses the default path on the remote server (you still need to include the `:'). The connection to the remote server is made with SSH. If you’d like to specify which port, user or private key to use for the SSH connection, we recommend you use the ~/.ssh/config file.</dd> 
<dt>-t, --tree</dt> 
<dd>after creating the backup set, print out the git tree id of the resulting backup.</dd> 
<dt>-c, --commit</dt> 
<dd>after creating the backup set, print out the git commit id of the resulting backup.</dd> 
<dt>-n, --name=<i>name</i></dt> 
<dd>after creating the backup set, create a git branch named <i>name</i> so that the backup can be accessed using that name. If <i>name</i> already exists, the new backup will be considered a descendant of the old <i>name</i>. (Thus, you can continually create new backup sets with the same name, and later view the history of that backup set to see how files have changed over time.)</dd> 
<dt>-d, --date=<i>date</i></dt> 
<dd>specify the date of the backup, in seconds since the epoch, instead of the current time.</dd> 
<dt>-f, --indexfile=<i>indexfile</i></dt> 
<dd>use a different index filename instead of $BUP_DIR/bupindex.</dd> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be used more than once). With one -v, prints every directory name as it gets backed up. With two -v, also prints every filename.</dd> 
<dt>-q, --quiet</dt> 
<dd>disable progress messages.</dd> 
<dt>--smaller=<i>maxsize</i></dt> 
<dd>don’t back up files &gt;= <i>maxsize</i> bytes. You can use this to run frequent incremental backups of your small files, which can usually be backed up quickly, and skip over large ones (like virtual machine images) which take longer. Then you can back up the large files less frequently. Use a suffix like k, M, or G to specify multiples of 1024, 1024*1024, 1024*1024*1024 respectively.</dd> 
<dt>--bwlimit=<i>bytes/sec</i></dt> 
<dd>don’t transmit more than <i>bytes/sec</i> bytes per second to the server. This is good for making your backups not suck up all your network bandwidth. Use a suffix like k, M, or G to specify multiples of 1024, 1024*1024, 1024*1024*1024 respectively.</dd> 
<dt>--strip</dt> 
<dd>strips the path that is given from all files and directories.</dd>
</dl> <p>A directory <i>/root/chroot/etc</i> saved with “bup save -n chroot --strip /root/chroot” would be saved as <i>/etc</i>. Note that currently, metadata will not be saved for the root directory (<i>/</i>) when this option is specified.</p> <dl> 
<dt>--strip-path=<i>path-prefix</i></dt> 
<dd>strips the given path prefix <i>path-prefix</i> from all files and directories.</dd>
</dl> <p>A directory <i>/root/chroot/webserver/etc</i> saved with “bup save -n webserver --strip-path=/root/chroot /root/chroot/webserver/etc” would be saved as <i>/webserver/etc</i>. Note that currently, metadata will not be saved for the root directory (<i>/</i>) when this option is specified.</p> <dl> 
<dt>--graft=<i>old_path</i>=<i>new_path</i></dt> 
<dd>a graft point <i>old_path</i>=<i>new_path</i> (can be used more than once).</dd>
</dl> <p>A directory <i>/root/chroot/a/etc</i> saved with “bup save -n chroot --graft /root/chroot/a=/chroot/a” would be saved as <i>/chroot/a/etc</i>. Note that currently, metadata will not be saved for the root directory (<i>/</i>) when this option is specified.</p> <dl> 
<dt>-<i>#</i>, --compress=<i>#</i></dt> 
<dd>set the compression level to # (a value from 0-9, where 9 is the highest and 0 is no compression). The default is 1 (fast, loose compression)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>$ bup index -ux /etc
Indexing: 1981, done.
$ bup save -r myserver: -n my-pc-backup --bwlimit=50k /etc
Reading index: 1981, done.
Saving: 100.00% (998/998k, 1981/1981 files), done.
$ ls /home/joe/chroot/httpd
bin var
$ bup index -ux /home/joe/chroot/httpd
Indexing: 1337, done.
$ bup save --strip -n joes-httpd-chroot /home/joe/chroot/httpd
Reading index: 1337, done.
Saving: 100.00% (998/998k, 1337/1337 files), done.
$ bup ls joes-httpd-chroot/latest/
bin/
var/
$ bup save --strip-path=/home/joe/chroot -n joes-chroot \
     /home/joe/chroot/httpd
Reading index: 1337, done.
Saving: 100.00% (998/998k, 1337/1337 files), done.
$ bup ls joes-chroot/latest/
httpd/
$ bup save --graft /home/joe/chroot/httpd=/http-chroot \
     -n joe
     /home/joe/chroot/httpd
Reading index: 1337, done.
Saving: 100.00% (998/998k, 1337/1337 files), done.
$ bup ls joe/latest/
http-chroot/
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-index(1), bup-split(1), bup-on(1), bup-restore(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
