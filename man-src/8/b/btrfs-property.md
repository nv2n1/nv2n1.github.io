---
title: "btrfs-property(8)"
name: "btrfs-property"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-property/"
description: "btrfs-property – get/set/list properties for given filesystem object"
---

<p>btrfs-property – get/set/list properties for given filesystem object</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs property &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs property</b> is used to get/set/list property for given filesystem object. The object can be an inode (file or directory), subvolume or the whole filesystem.</p>
<p><b>btrfs property</b> provides an unified and user-friendly method to tune different btrfs properties instead of using the traditional method like <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt; or <a href="/docs/linux/man/1-lsattr/">lsattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/lsattr.1.html&gt;.</p> <h3>Object types</h3>
<p>A property might apply to several object types so in some cases it's necessary to specify that explicitly, however it's not needed in the most common case of files and directories.</p>
<p>The subcommands take parameter <i>-t</i>, use first letter as a shortcut (<i>f/s/d/i</i>) of the type:</p> <ul> <li>filesystem</li> <li>subvolume</li> <li>device</li> <li>inode (file or directory)</li>
</ul><h3>Inode properties</h3> <dl> 
<dt><b>compression</b></dt> 
<dd>compression algorithm set for an inode (it's not possible to set the compression level this way), possible values:</dd>
</dl> <ul> <li><i>lzo</i></li> <li><i>zlib</i></li> <li><i>zstd</i></li> <li><i>no</i> or <i>none</i> - disable compression (equivalent to <b>chattr +m</b>)</li> <li><i>&quot;&quot;</i> (empty string) - set the default value</li>
</ul> <p><b>Note:</b></p> <p>This has changed in version 5.18 of btrfs-progs and requires kernel 5.14 or newer to work.</p><h3>Subvolume properties</h3> <dl> 
<dt><b>ro</b></dt> 
<dd>read-only flag of subvolume: true or false. Please also see section <i>SUBVOLUME FLAGS</i> in <a href="/docs/linux/man/8-btrfs-subvolume/">btrfs-subvolume</a>(8) &lt;&gt; for possible implications regarding incremental send.</dd>
</dl><h3>Filesystem properties</h3> <dl> 
<dt><b>label</b></dt> 
<dd>label of the filesystem. For an unmounted filesystem, provide a path to a block device as object. For a mounted filesystem, specify a mount point.</dd>
</dl><h2>SUBCOMMAND</h2> <dl> 
<dt><b>get [-t &lt;type&gt;] &lt;object&gt; [&lt;name&gt;]</b></dt> 
<dd>Read value of a property <i>name</i> of btrfs <i>object</i> of given <i>type</i>, empty <i>name</i> will read all of them</dd> 
<dt><b>list [-t &lt;type&gt;] &lt;object&gt;</b></dt> 
<dd>List available properties with their descriptions for the given object.</dd>
</dl><dl> 
<dt><b>set [-f] [-t &lt;type&gt;] &lt;object&gt; &lt;name&gt; &lt;value&gt;</b></dt> 
<dd>Set <i>value</i> of property <i>name</i> on a given btrfs object. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-f</b></dt> 
<dd>Force the change. Changing some properties may involve safety checks or additional changes that depend on the properties semantics.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Set compression on a file:</p> 
<pre>$ touch file1
$ btrfs prop get file1
[ empty output ]
$ btrfs prop set file1 compression zstd
$ btrfs prop get file1
compression=zstd
</pre>
<p>Make a writeable subvolume read-only:</p> 
<pre>$ btrfs subvol create subvol1
[ fill subvol1 with data ]
$ btrfs prop get subvol1
ro=false
$ btrfs prop set subvol1 ro true
ro=true
</pre>
<h2>EXIT STATUS</h2>
<p><b>btrfs property</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;, <a href="/docs/linux/man/1-lsattr/">lsattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/lsattr.1.html&gt;, <a href="/docs/linux/man/1-chattr/">chattr</a>(1) &lt;https://man7.org/linux/man-pages/man1/chattr.1.html&gt;</p>
