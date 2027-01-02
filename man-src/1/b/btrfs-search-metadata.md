---
title: "btrfs-search-metadata(1)"
name: "btrfs-search-metadata"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btrfs-search-metadata/"
description: "btrfs-search-metadata – lookup btrfs metadata"
---

<p>btrfs-search-metadata – lookup btrfs metadata</p>
 <h2>SYNOPSIS</h2>
<pre><code>btrfs-search-metadata &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>btrfs-search-metadata</i> program can be used to execute search queries in order to look up metadata items of an online, mounted btrfs filesystem. Unlike the btrfs inspect-internal dump-tree command, which directly reads from disk, <i>btrfs-search-metadata</i> only uses the kernel SEARCH ioctl function.</p>
<p>Besides being able to get any metadata slice from any tree, there are a number of convenience presets that execute predefined search queries.</p>
 <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help message and exit.</dd> 
<dt><b>--format </b><b>keys|short|long</b></dt> 
<dd>Print metadata items as <b>keys</b> only, as a <b>short</b> single line per item (default), or <b>long</b> output with full contents of all fields.  </dd>
</dl> <h2>SUBCOMMANDS</h2>
<p><b>chunks</b> <i>&lt;path&gt;</i></p>
<p>Display all chunk items from the chunk tree, as well as the stripe items that they contain.</p>
<p><b>block_groups</b> <i>&lt;path&gt;</i></p>
<p>Display all block group items from the extent tree.</p>
<p><b>dev_extents</b> <i>&lt;path&gt;</i></p>
<p>Display all device extent items from the device tree.</p>
<p><b>file</b> <i>&lt;path&gt;</i></p>
<p>Display all information btrfs knows about a file or directory.</p>
<p><b>inode</b> -t|--tree <i>&lt;tree&gt;</i> --inum <i>&lt;inum&gt;</i> <i>&lt;path&gt;</i></p>
<p>Display all information about an inode number in a subvolume tree.</p>
<p><b>devices</b> <i>&lt;path&gt;</i></p>
<p>Display all device items from the device tree.</p>
<p><b>orphans</b> <i>&lt;path&gt;</i></p>
<p>Display all orphan items from the root tree.</p>
<p><b>dump</b> -t|--tree <i>&lt;tree&gt;</i> [--min-key <i>&lt;MIN_KEY&gt;</i>] [--max-key <i>&lt;MAX_KEY&gt;</i>] <i>&lt;path&gt;</i></p>
<p>Dump an arbitrary slice of metadata items from any tree. A key should be specified in the regular form as '(&lt;objectid&gt; &lt;type&gt; &lt;offset&gt;)', e.g. '(EXTENT_TREE ROOT_ITEM 0)'. The number -1 can be used instead of the maximum value for a field. This can be very useful when dumping all metadata items for a specific objectid. For example, what the <b>inode</b> subcommand does is searching with min-key '(&lt;inum&gt; 0 0)' and max-key '(&lt;inum&gt; -1 -1)'</p>
<p><b>block_group_contents</b> --vaddr <i>&lt;vaddr&gt;</i> <i>&lt;path&gt;</i></p>
<p>Dump the contents of a block group (from the extent tree) from the specified virtual address of the start of the block group to its end. Use the block_groups subcommand to list block group addresses.</p>
<p><b>block_group_free_space</b> --vaddr <i>&lt;vaddr&gt;</i> <i>&lt;path&gt;</i></p>
<p>Dump the free space extents for a block group (from the free space tree) for the block group at the specified virtual address. Use the block_groups subcommand to list block group addresses.</p>
 <h2>SEE ALSO</h2>
<p>This program is an example of what can be done using the python-btrfs library.</p>
<p>Source and documentation on github: https://github.com/knorrie/python-btrfs</p>
