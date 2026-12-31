---

title: "e2cp(1)"
name: "e2cp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-e2cp/"
description: "e2cp – copies files from/to an e2fs filesystem"
---

<p>e2cp – copies files from/to an e2fs filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>e2cp [options] files... dest</code></pre><h2>DESCRIPTION</h2>
<p>The <b>e2cp</b> command copies files to/from an e2fs filesystem from/to the machine's filesystem.</p> <h2>OPTIONS</h2>
<p>A single `-' (dash) can be used instead of a file name to indicate standard input/output.</p>
<dl> 
<dt><b>-0</b></dt> 
<dd>Input lines terminated by a null character.</dd> 
<dt><b>-a</b></dt> 
<dd>Absolute directory names - create directories instead of just copying into the destination. Only valid for copying into an ext2fs filesystem.</dd> 
<dt><b>-d <i>dest_dir</i></b></dt> 
<dd>Destination of files to be copied. May be in the ext2fs filesystem or the host filesystem.</dd> 
<dt><b>-G <i>gid</i></b></dt> 
<dd>Set the default group to gid.</dd> 
<dt><b>-O <i>uid</i></b></dt> 
<dd>Set the default file owner to uid.</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve host file attributes (permissions, times, etc.) when copying files.</dd> 
<dt><b>-P <i>mode</i></b></dt> 
<dd>Set the file permissions (ie 755, 666).</dd> 
<dt><b>-s <i>src_dir</i></b></dt> 
<dd>The source of the files to be copied.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Copy a file and use the default permission and ownership of the current user:</p>
<p> <br/> e2cp README.txt /tmp/boot.img:/tmp</p>
<p>Do the same thing, but keep permissions &amp; ownership:</p>
<p> <br/> e2cp -p README.txt /tmp/boot.img:/tmp</p>
<p>Dump a file to standard out:</p>
<p> <br/> e2cp /tmp/boot.img:/tmp/README.txt - | wc</p>
<p>Get a file from standard input and put it on an unmounted partition:</p>
<p> <br/> tar cf - /data/logs|gzip| e2cp - /dev/hdb1:/backup/logs.tar.gz</p>
<p>Copy the files from one directory and put them under another directory on an unmounted partition, keeping the original paths, permissions &amp; ownership:</p>
<p> <br/> find /data -type f |tee filelist | e2cp -apv -d /dev/hdb1:/mirror</p>
<p>Copy files from a directory on an unmounted partition to a local directory (Note: this does not recreate the directories in the local filesystem, yet). The list of files are read from standard input:</p>
<p> <br/> e2cp -pv -s /dev/hdb1:/mirror -d /data2 &lt; filelist</p>
<p>Copy a file to a file system and make the group and ownership root</p>
<p> <br/> e2cp -G 0 -O 0 myfile /tmp/boot.img/boot/rootfile</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-e2tools/">e2tools</a></b>(7), <b><a href="/docs/linux/man/1-e2ln/">e2ln</a></b>(1), <b><a href="/docs/linux/man/1-e2ls/">e2ls</a></b>(1), <b><a href="/docs/linux/man/1-e2mkdir/">e2mkdir</a></b>(1), <b><a href="/docs/linux/man/1-e2mv/">e2mv</a></b>(1), <b><a href="/docs/linux/man/1-e2rm/">e2rm</a></b>(1), <b><a href="/docs/linux/man/1-e2tail/">e2tail</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The <b>e2tools</b> were written by Keith Sheffield &lt;sheff@pobox.com&gt;.</p>
<p>This manual page was written by Lucas Wall &lt;lwall@debian.org&gt;, for the Debian project (but may be used by others).</p>
