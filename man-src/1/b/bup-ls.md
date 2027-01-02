---
title: "bup-ls(1)"
name: "bup-ls"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-ls/"
description: "bup-ls – list the contents of a bup repository"
---

<p>bup-ls – list the contents of a bup repository</p> <h2>SYNOPSIS</h2>
<pre><code>bup ls [-r host:[path]] [OPTION...] &lt;paths...&gt;</code></pre><h2>DESCRIPTION</h2>
<p>bup ls lists files and directories in your bup repository using the same directory hierarchy as they would have with bup-fuse(1).</p>
<p>The top level directory contains the branch (corresponding to the -n option in bup save), the next level is the date of the backup, and subsequent levels correspond to files in the backup.</p>
<p>When bup ls is asked to output on a tty, and -l is not specified, it formats the output in columns so it can list as much as possible in as few lines as possible. However, when -l is specified or bup is asked to output to something other than a tty (say you pipe the output to another command, or you redirect it to a file), it will print one file name per line. This makes the listing easier to parse with external tools.</p>
<p>Note that bup ls doesn’t show hidden files by default and one needs to use the -a option to show them. Files are hidden when their name begins with a dot. For example, on the topmost level, the special directories named .commit and .tag are hidden directories.</p>
<p>Once you have identified the file you want using bup ls, you can view its contents using bup join or git show.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-r, --remote=<i>host</i>:[<i>path</i>]</dt> 
<dd>list information for the repository at <i>path</i> on the indicated <i>host</i>. If <i>path</i> is omitted, uses the default path on the remote server (you still need to include the `:'). The connection to the remote server will be made by SSH. If you’d like to specify the port, user, or private key, we recommend you use the ~/.ssh/config file (<a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)).</dd> 
<dt>-s, --hash</dt> 
<dd>show hash for each file/directory.</dd> 
<dt>-a, --all</dt> 
<dd>show hidden files.</dd> 
<dt>-A, --almost-all</dt> 
<dd>show hidden files, except “.” and “..”.</dd> 
<dt>-d, --directory</dt> 
<dd>show information about directories themselves, rather than their contents, and don’t follow symlinks.</dd> 
<dt>-l</dt> 
<dd>provide a detailed, long listing for each item.</dd> 
<dt>-F, --classify</dt> 
<dd>append type indicator: dir/, symlink@, fifo|, socket=, and executable*.</dd> 
<dt>--file-type</dt> 
<dd>append type indicator: dir/, symlink@, fifo|, socket=.</dd> 
<dt>--human-readable</dt> 
<dd>print human readable file sizes (i.e. 3.9K, 4.7M).</dd> 
<dt>--numeric-ids</dt> 
<dd>display numeric IDs (user, group, etc.) rather than names.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>bup ls /myserver/latest/etc/profile
bup ls -a /
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-join(1), bup-fuse(1), bup-ftp(1), bup-save(1), <a href="/docs/linux/man/1-git-show/">git-show</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Avery Pennarun <a href="mailto:apenwarr@gmail.com">apenwarr@gmail.com</a>.</p>
