---

title: "archivemount(1)"
name: "archivemount"
section: "1"
letter: "a"
url: "/docs/linux/man/1-archivemount/"
description: "archivemount – mount an archive for access as a filesystem"
---

<p><code>archivemount</code> – mount an archive for access as a filesystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>archivemount</code></td> <td>[<code>-hVdf</code>] [<code>-o</code> <var>option</var>[,<var>option</var>]…]… <var>archive</var> <var>mountpoint</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Mounts, through fuse(8), a file tree contained in <var>archive</var> on directory <var>mountpoint</var>. <code>umount</code> and <code>fusermount</code> <code>-u</code> can undo this mapping.</p> <h2>EXAMPLES</h2> <pre><code>$</code> <code>ls</code>
files.tar.gz    mnt/
<code>$</code> <code>tar</code> <code>-tf</code> files.tar.gz
file1           file2
<code>$</code> <code></code></pre><p>archivemount files.tar.gz mnt
<code>$</code> <code>ls mnt</code>
file1 file2
<code>$</code> <code>echo</code> <code>zupa &gt;</code> mnt/file3
<code>$</code> <code>rm</code> mnt/file1
<code>$</code> <code>umount</code> mnt
<code>$</code> <code>ls</code>
files.tar.gz files.tar.gz.orig mnt/
<code>$</code> <code>tar</code> <code>-tf</code> files.tar.gz
file2 file3</p>
 <pre><code>$</code> <code>tar</code> <code>-tf</code> voreutils.tar.gz
src/            src/…
man/            man/aliases              man/basename.1
README.md
<code>$</code> <code></code></pre><p>archivemount <code>-o</code> <code>subtree</code>=<var>man</var> voreutils.tar.gz mnt
<code>$</code> <code>ls</code> mnt
aliases basename.1</p> <h2>OPTIONS</h2>
<p>See fuse(8) for a complete list of the baseline FUSE options supported. The following options are handled specially by <code>archivemount</code>:</p>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Write usage and all available options to standard error stream, then exit.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Write version of <code>archivemount</code>, libarchive, and FUSE to the standard output stream, then exit.  </dd> 
<dt><code>-r</code>, <code>-o</code> <code>ro</code>, <code>-o</code> <code>readonly</code>: Disable writes entirely.</dt> <dd style="width: auto;"> </dd> 
<dt><code>-o</code> <code>password</code></dt> 
<dd>Prompt for archive passphrase.</dd> 
<dt><code>-o</code> <code>nobackup</code></dt> 
<dd>When saving writes, the original <var>archive</var> is moved to &quot;<var>archive</var><code>.orig</code>&quot;. This flag removes that file afterward.</dd> 
<dt><code>-o</code> <code>nosave</code></dt> 
<dd>Allow writes in memory, but don't actually write them out on unmount.  </dd> 
<dt><code>-o</code> <code>subtree</code>=<var>regex</var></dt> 
<dd>Hide files not matching <var>regex</var>, and on those that do match, remove the matched prefix (cf. second example above). <var>regex</var> is a basic regular expression that behaves as-if prepended with the equivalent of &quot;<code>^.?</code>&quot;. Implies <code>-r</code>.</dd> 
<dt><code>-o</code> <code>formatraw</code></dt> 
<dd><var>archive</var> is actually a compressed file, made available under <var>mounpoint</var>/<var>saved-filename</var> or <var>mounpoint</var>/data. Implies <code>-r</code>.</dd>
</dl> <h2>BUGS</h2>
<p>Writing archives, probably.</p> <h2>ARCHIVE FORMATS</h2>
<p>See <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3) for a definitive list, but all kinds of <code>tar</code>/ustar/<code>pax</code>/<code>cpio</code> archives, 7-Zip, ISO9660, <code>ar</code>, and RAR/Zip may be read. These may be compressed with <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-xz/">xz</a>(1), <a href="/docs/linux/man/1-zstd/">zstd</a>(1), &amp;c. and are processed transparently. The same applies for writing (except you can't write RARs).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fusermount/">fusermount</a>(1), <a href="/docs/linux/man/3-libarchive/">libarchive</a>(3), <a href="/docs/linux/man/7-regex/">regex</a>(7), fuse(8), <a href="/docs/linux/man/8-umount/">umount</a>(8)</p>
