---
title: "gfs2_edit(8)"
name: "gfs2_edit"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_edit/"
description: "gfs2_edit – Display, print or edit GFS2 or GFS internal structures."
---

<p>gfs2_edit – Display, print or edit GFS2 or GFS internal structures.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfs2_edit [OPTION]... [DEVICE]</code></pre><h2>DESCRIPTION</h2>
<p>The gfs2_edit command is a tool used to examine, edit or display internal data structures of a GFS2 or GFS file system. The gfs2_edit command can be run interactively, as described below in INTERACTIVE MODE.</p>
<p>Caution: Several options of the gfs2_edit command alter the file system metadata and can cause file system corruption. These options should be used with great care.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> [<i>struct</i> | <i>block</i>] [<i>blocktype</i>] [<i>blockalloc [val]</i>] [<i>blockbits</i>] [<i>blockrg</i>] [<i>find sb|rg|rb|di|in|lf|jd|lh|ld|ea|ed|lb|13|qc</i>] [<i>field &lt;field&gt; [val]</i>]</dt> 
<dd>Print a gfs2 data structure in human-readable format to stdout. You can enter either a block number or a data structure name. Block numbers may be specified in hex (e.g., 0x10) or decimal (e.g., 16). <p>You can specify the following well-known locations with the -p option.</p> <p><i>sb</i>, <i>superblock</i> - Print the superblock.</p> <p><i>root</i> - Print the root directory.</p> <p><i>master</i> - Print the master system directory.</p> <p><i>jindex</i> - Print the journal index system directory.</p> <p><i>per_node</i> - Print the per_node system directory.</p> <p><i>inum</i> - Print the system inum file.</p> <p><i>statfs</i> - Print the system statfs file.</p> <p><i>rindex</i>, <i>rgindex</i> - Print the resource group index system file.</p> <p><i>rg X</i> - Print the resource group information for RG X (zero-based).</p> <p><i>rgs</i> - Print the resource group information.</p> <p><i>quota</i> - Print the contents of the system quota file.</p> <p><i>identify</i> - Identify a data block rather than print the block's contents.</p> <p><i>size</i> - Print the device size information.</p> <p><i>journalX</i> - Print the contents of journal X, where X is a journal number from 0 to &lt;the number of journals in your file system - 1&gt;. Only the journal headers and journal descriptors are dumped. For journal descriptors, this option prints out every file system block number logged in that section of the journal. The actual journaled blocks are not printed.</p> <p>If you specify a block number rather than a structure name, gfs2_edit will print out a breakdown of the structure for that block. For example: <b>gfs2_edit -p sb</b> will print the superblock, but so does <b>gfs2_edit -p 0x10</b> and <b>gfs2_edit -p 16</b>.</p> <p>If you specify -p without a block or structure name, gfs2_edit prints the superblock.</p> <p>You can specify more than one data structure with a single -p option. For example, <b>gfs2_edit -p inum statfs /dev/sda1</b> prints the system inum file and the system statfs file on /dev/sda1.</p> <p>Optionally, you may specify the keyword <i>blocktype</i> to print out the gfs2 block type for the specified block. Valid gfs2 block types are: 0 (Clump), 1 (Superblock), 2 (Resource Group Header), 3 (Resource Group Bitmap), 4 (Dinode), 5 (Indirect Block), 6 (Leaf), 7 (Journaled data), 8 (Log Header), 9 (Log descriptor), 10 (Extended attribute), 11 (Eattr Data), 12 (Log Buffer), 13 (Invalid), and 14 (Quota Change).</p> <p>Optionally, you may specify the keyword <i>blockalloc</i> with an optional value to assign. If no value is specified, the blockalloc keyword will print the block allocation type for the specified block. Valid block allocation types are: 0 (Free block), 1 (Data block), 2 (Unlinked block), and 3 (Metadata block). If a value from 0 to 3 is specified, the resource group bitmap will be changed to the new value. This may be used, for example, to artificially free or allocate a block in order to test fsck.gfs2's ability to detect and fix the problem.</p> <p>Optionally, you may specify the keyword <i>blockbits</i>. This option will locate and print the block containing the bitmap corresponding to the specified block.</p> <p>Optionally, you may specify the keyword <i>blockrg</i>. This option will locate and print the block number of the resource group that holds information about the specified block.</p> <p>You may also use gfs2_edit to find the next occurrence of a metadata block of a certain type. Valid metadata types are: <i>none</i> (unused metadata clump block), <i>sb</i> (superblock), <i>rg</i> (resource group), <i>rb</i> (rg bitmap), <i>di</i> (disk inode aka dinode), <i>in</i> (indirect block list), <i>lf</i> (directory leaf), <i>jd</i> (journaled data), <i>lh</i> (journal log header), <i>ld</i> (journal log descriptor), <i>ea</i> (extended attribute), <i>ed</i> (ea data block), <i>lb</i> (log buffer), <i>13</i> (unused block type 13), <i>qc</i> (quota change). The block AFTER the one specified with -p is the starting point for the search. For example, if you specify <b>gfs2_edit -p rg 12 find rg</b> <b>/dev/your/device</b>, it will find the rg that follows rg 12 (normally, this would be rg 13). Note, however, that since metadata often appears in the journals, it could be a copy of a different RG, inside a journal. Also note that gfs2_edit will only find <b>allocated</b> metadata blocks unless the type specified is none, sb, rg or rb. In other words, if you try to find a disk inode, it will only find an allocated dinode, not a deallocated one.</p> <p>Optionally, you may specify the keyword <i>field</i> followed by a valid metadata field name. Right now, only the fields in disk inodes and resource groups are allowed. If no value is specified after the field, the value of the field will be printed to stdout. If a value is specified, the field's value will be changed. This may be used, for example, to artificially change the di_size field for an inode in order to test fsck.gfs2's ability to detect and fix the problem.</p>  </dd> 
<dt><b>-s</b> [<i>structure</i> | <i>block</i>]</dt> 
<dd>Specify a starting block for interactive mode. Any of the well-known locations found in the -p option may be specified. If you want to start on a particular resource group, specify it in quotes, e.g. -s &quot;rg 3&quot;</dd> 
<dt><b>-h, -help, -usage</b></dt> 
<dd>Print help information.</dd> 
<dt><b>-c</b> [<i>0</i> | <i>1</i>]</dt> 
<dd>Use alternate color scheme for interactive mode: 0=normal (dark colors on white background), or 1 (light colors on black background).</dd> 
<dt><b>-V</b></dt> 
<dd>Print program version information only.</dd> 
<dt><b>-x</b></dt> 
<dd>Print in hex mode.</dd> 
<dt><b>-z &lt;0-9&gt;</b></dt> 
<dd>Compress metadata with gzip compression level 1 to 9 (default 9). 0 means no compression at all.</dd> 
<dt><b>rg</b> <i>&lt;rg&gt;</i> <i>&lt;device&gt;</i></dt> 
<dd>Print the contents of Resource Group <i>&lt;rg&gt;</i> on <i>&lt;device&gt;</i>. <p><i>&lt;rg&gt;</i> is a number from 0 to X - 1, where X is the number of RGs.</p> </dd> 
<dt><b>rgcount</b> <i>&lt;device&gt;</i></dt> 
<dd>Print the number of Resource Groups in the file system on <i>&lt;device&gt;</i>.</dd> 
<dt><b>rgflags</b> <i>&lt;rg&gt;</i> [<i>new_value</i>] <i>&lt;device&gt;</i></dt> 
<dd>Print and/or modify the rg_flags value of Resource Group <i>&lt;rg&gt;</i> on <i>&lt;device&gt;</i>. <p><i>&lt;rg&gt;</i> is a number from 0 to X - 1, where X is the number of RGs. If <i>new_value</i> is not specified, the current rg_flags value will be printed but not modified. If <i>new_value</i> is specified, the rg_flags field will be overwritten with the new value.</p> </dd> 
<dt><b>printsavedmeta</b> <i>&lt;filename.gz&gt;</i></dt> 
<dd>Print off a list of blocks from &lt;filename.gz&gt; that were saved with the savemeta option.</dd> 
<dt><b>savemeta</b> <i>&lt;device&gt;</i> <i>&lt;filename.gz&gt;</i></dt> 
<dd>Save off the GFS2 metadata (not user data) for the file system on the specified device to a file given by &lt;filename&gt;. You can use this option to analyze file system problems without revealing sensitive information that may be contained in the files. This option works quickly by using the system bitmap blocks in the resource groups to determine the location of all the metadata. If there is corruption in the bitmaps, resource groups or rindex file, this method may fail and you may need to use the savemetaslow option. The destination file is compressed using gzip unless -z 0 is specified.</dd> 
<dt><b>savemetaslow</b> <i>&lt;device&gt;</i> <i>&lt;filename.gz&gt;</i></dt> 
<dd>Save off GFS2 metadata, as with the savemeta option, examining every block in the file system for metadata. This option is less prone to failure due to file system corruption than the savemeta option, but it is extremely slow. The destination file is compressed using gzip unless -z 0 is specified.</dd> 
<dt><b>savergs</b> <i>&lt;device&gt;</i> <i>&lt;filename.gz&gt;</i></dt> 
<dd>Save off only the GFS2 resource group metadata for the file system on the specified device to a file given by &lt;filename&gt;. The destination file is compressed using gzip unless -z 0 is specified.</dd> 
<dt><b>restoremeta</b> <i>&lt;filename&gt;</i> <i>&lt;dest device&gt;</i></dt> 
<dd>Take a compressed or uncompressed file created with the savemeta option and restores its contents on top of the specified destination device. <b>WARNING</b>: When you use this option, the file system and all data on the destination device is destroyed. Since only metadata (but no data) is restored, every file in the resulting file system is likely to be corrupt. The ONLY purpose of this option is to examine and debug file system problems by restoring and examining the state of the saved metadata. If the destination file system is the same size or larger than the source file system where the metadata was saved, the resulting file system will be the same size as the source. If the destination device is smaller than the source file system, gfs2_edit will restore as much as it can, then quit, leaving you with a file system that probably will not mount, but from which you might still be able to figure out what is wrong with the source file system.  </dd>
</dl> <h2>INTERACTIVE MODE</h2>
<p>If you specify a device on the gfs2_edit command line and you specify no options other than -c, gfs2_edit will act as an interactive GFS2 file system editor for the file system you specify. There are three display modes: hex mode, structure mode and pointers mode. You use the m key to switch between the modes, as described below. The modes are as follows:</p>
<dl> 
<dt>Hex mode (default)</dt> 
<dd>Display or edit blocks of the file system in hexadecimal and ascii. <p>Lines at the top indicate the currently displayed block in both hex and decimal. If the block contains a GFS2 data structure, the name of that structure will appear in the upper right corner of the display. If the block is a well-known block, such as the superblock or rindex, there will be a line to indicate what it is.</p> <p>In hex mode, you can edit blocks by pressing <b>&lt;enter&gt;</b> and entering hexadecimal digits to replace the highlighted hex digits. Do NOT precede the numbers with &quot;0x&quot;. For example, if you want to change the value at offset 0x60 from a 0x12 to 0xef, position your cursor to offset 0x60, so that the 12 is highlighted, then press <b>&lt;enter&gt;</b> and type in &quot;ef&quot;. Press <b>&lt;escape&gt;</b> or <b>&lt;enter&gt;</b> to exit edit mode.</p> <p>In hex mode, different colors indicate different things. For example, in the default color scheme, the GFS2 data structure will be black, data offsets will be light blue, and actual data (anything after the gfs2 data structure) will be red.</p>  </dd> 
<dt>Structure mode</dt> 
<dd>Decode the file system block into its GFS2 structure and display the values of that structure. This mode is most useful for jumping around the file system. For example, you can use the arrow keys to position down to a pointer and press <b>J</b> to jump to that block.  </dd> 
<dt>Pointers mode</dt> 
<dd>Display any additional information appearing on the block. For example, if an inode has block pointers, this will display them and allow you to scroll through them. You can also position to one of them and press <b>J</b> to jump to that block.  </dd>
</dl> <h2>Interactive mode command keys:</h2>
<dl> 
<dt><b>q</b> or <b>&lt;esc&gt;</b></dt> 
<dd>The <b>q</b> or <b>&lt;escape&gt;</b> keys are used to exit gfs2_edit.  </dd> 
<dt><b>&lt;arrow/movement keys&gt;</b> up, down, right, left, pg-up, pg-down, home, end</dt> 
<dd>The arrow keys are used to highlight an area of the display. The <b>J</b> key may be used to jump to the block that is highlighted.  </dd> 
<dt><b>m</b> - Mode switch</dt> 
<dd>The <b>m</b> key is used to switch between the three display modes. The initial mode is hex mode. Pressing the <b>m</b> key once switches to structure mode. Pressing it a second time switches from structure mode to pointers mode. Pressing it a third time takes you back to hex mode again.  </dd> 
<dt><b>j</b> - Jump to block</dt> 
<dd>The <b>j</b> key jumps to the block number that is currently highlighted. In hex mode, hitting J will work when any byte of the pointer is highlighted.  </dd> 
<dt><b>g</b> - Goto block</dt> 
<dd>The <b>g</b> key asks for a block number, then jumps there. Note that in many cases, you can also arrow up so that the current block number is highlighted, then press <b>&lt;enter&gt;</b> to enter a block number to jump to.  </dd> 
<dt><b>h</b> - Help display</dt> 
<dd>The <b>h</b> key causes the interactive help display to be shown.  </dd> 
<dt><b>e</b> - Extended mode</dt> 
<dd>The <b>e</b> key causes gfs2_edit to switch to extended (&quot;pointers&quot;) mode.  </dd> 
<dt><b>c</b> - Color scheme</dt> 
<dd>The <b>c</b> key causes gfs2_edit to switch to its alternate color scheme.  </dd> 
<dt><b>f</b> - Forward block</dt> 
<dd>The <b>f</b> key causes you to scroll forward one block. This does not affect the &quot;jump&quot; status. In other words, if you use the <b>f</b> key to move forward several blocks, pressing <b>&lt;backspace&gt;</b> will not roll you back up.  </dd> 
<dt><b>&lt;enter&gt;</b> - Edit value</dt> 
<dd>The <b>&lt;enter&gt;</b> key causes you to go from display mode to edit mode. If you are in hex mode and you hit enter, you can type new hex values at the cursor's current location. Note: pressing <b>&lt;enter&gt;</b> in structure mode allows you to enter a new value, with the following restrictions: For gfs2 disk inodes and resource groups, it will actually change the value on disk. However, inode numbers may not be changed. For all other structures, the values entered are ignored. <p>If you use the up arrow key to highlight the block number, then press <b>&lt;enter&gt;</b>, you may then enter a new block number, or any of the well-known block locations listed above (e.g. sb, rindex, inum, rg 17, etc.) and gfs2_edit will jump to the block specified. If you specify a slash character followed by a metadata type, gfs2_edit will search for the next occurrence of that metadata block type, and jump there. It will take you to block 0 if it does not find any more blocks of the specified metadata type.</p>  </dd> 
<dt><b>&lt;home&gt;</b></dt> 
<dd>If you are in pointers mode, this takes you back to the starts of the pointers you are viewing. Otherwise it takes you back to the superblock.  </dd> 
<dt><b>&lt;backspace&gt;</b></dt> 
<dd>This takes you back to the block you were displaying before a jump.  </dd> 
<dt><b>&lt;space&gt;</b></dt> 
<dd>This takes you forward to the block you were displaying when you hit <b>&lt;backspace&gt;</b>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>gfs2_edit /dev/roth_vg/roth_lv</dt> 
<dd>Display and optionally edit the file system on /dev/roth_vg/roth_lv  </dd> 
<dt>gfs2_edit -p sb /dev/vg0/lvol0</dt> 
<dd>Print the superblock of the gfs2 file system located on /dev/vg0/lvol0.  </dd> 
<dt>gfs2_edit -p identify 2746 2748 /dev/sda2</dt> 
<dd>Print out what kind of blocks are at block numbers 2746 and 2748 on device /dev/sda2.  </dd> 
<dt>gfs2_edit -p rindex /dev/sda1</dt> 
<dd>Print the resource group index system file located on device /dev/sda1.  </dd> 
<dt>gfs2_edit savemeta /dev/sda1 /tmp/our_fs.gz</dt> 
<dd>Save off all metadata (but no user data) to file /tmp/our_fs.gz  </dd> 
<dt>gfs2_edit -p root /dev/my_vg/my_lv</dt> 
<dd>Print the contents of the root directory in /dev/my_vg/my_lv.  </dd> 
<dt>gfs2-edit -x -p 0x3f7a /dev/sda1</dt> 
<dd>Print the contents of block 16250 of /dev/sda1 in hex.  </dd> 
<dt>gfs2_edit -p 12345 /dev/sdc2</dt> 
<dd>Print the gfs2 data structure at block 12345.  </dd> 
<dt>gfs2_edit rgcount /dev/sdb1</dt> 
<dd>Print how many Resource Groups exist for /dev/sdb1.  </dd> 
<dt>gfs2_edit -p rg 17 /dev/sdb1</dt> 
<dd>Print the contents of the eighteenth Resource Group on /dev/sdb1.  </dd> 
<dt>gfs2_edit rgflags 3 /dev/sdb1</dt> 
<dd>Print the rg_flags value for the fourth Resource Group on /dev/sdb1.  </dd> 
<dt>gfs2_edit rgflags 3 8 /dev/sdb1</dt> 
<dd>Set the GFS2_RGF_NOALLOC flag on for the fourth Resource Group on /dev/sdb1.  </dd> 
<dt>gfs2_edit -p 25 blockalloc /dev/roth_vg/roth_lv</dt> 
<dd>Print the block allocation type of block 25. May produce this output: 3 (Metadata)  </dd> 
<dt>gfs2_edit -p 25 blockalloc 1 /dev/roth_vg/roth_lv</dt> 
<dd>Change the block allocation type of block 25 to data. May produce this output: 1  </dd> 
<dt>gfs2_edit -p 25 blocktype /dev/roth_vg/roth_lv</dt> 
<dd>Print the metadata block type of block 25. May produce this output: 4 (Block 25 is type 4: Dinode)  </dd> 
<dt>gfs2_edit -p 25 field di_size /dev/roth_vg/roth_lv</dt> 
<dd>Print the di_size field of block 25. May produce this output: 134217728  </dd> 
<dt>gfs2_edit -x -p 25 field di_size /dev/roth_vg/roth_lv</dt> 
<dd>Print the di_size field of block 25, in hexadecimal. May produce this output: 0x8000000  </dd> 
<dt>gfs2_edit -p 25 field di_size 0x4000 /dev/roth_vg/roth_lv</dt> 
<dd>Change the di_size field of block 25 to the hexadecimal value 0x4000. May produce this output: 16384</dd>
</dl> <h2>KNOWN BUGS</h2>
<dl> 
<dt>The directory code does not work well. It might be confused</dt> 
<dd>by directory &quot;sentinel&quot; entries.</dd>
</dl>
