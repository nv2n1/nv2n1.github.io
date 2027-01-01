---
title: "lfs-getstripe(1)"
name: "lfs-getstripe"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-getstripe/"
description: "lfs-getstripe – Lustre client command to print layout parameters of a file"
---

<p>lfs-getstripe – Lustre client command to print layout parameters of a file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs getstripe</code></td> <td>[<b>--component-count</b>|<b>--comp-count</b>] <br/> [<b>--component-end</b>|<b>--comp-end</b>|<b>-E</b>[<b>=</b>[<b>+-</b>]<i>END_OFFSET</i> [<b>KMGTPE</b>]] <br/> [<b>--component-flags</b>|<b>--comp-flags</b>[<b>=</b><i>COMP_FLAGS</i>]] <br/> [<b>--component-id</b>|<b>--comp-id</b> [=<i>COMP_ID</i>]|<b>-I</b>[<i>COMP_ID</i>]] <br/> [<b>--component-start</b>[<b>=</b>[<b>+-</b>]<i>START_OFFSET</i>[<b>KMGTPE</b>]]] <br/> [<b>--extension-size</b>|<b>--ext-size</b>|<b>-z</b>] [<b>--default</b>|<b>-D</b>] [<b>--directory</b>|<b>-d</b>] [<b>--fid</b>|<b>-F</b>] [<b>--generation</b>|<b>-g</b>] [<b>--help</b>|<b>-h</b>] [<b>--hex-idx</b>] [<b>--layout</b>|<b>-L</b>] [<b>--mdt</b>|<b>--mdt-index</b>|<b>-m</b>] [<b>--ost</b>|<b>-O</b> <i>OST_NAME</i>] [<b>--pool</b>|<b>-p</b>] [<b>--quiet</b>|<b>-q</b>] [<b>--recursive</b>|<b>-r</b>] [<b>--raw</b>|<b>-R</b>] [<b>--stripe-count</b>|<b>-c</b>] [<b>--stripe-index</b>|<b>-i</b>] [<b>--stripe-size</b>|<b>-S</b>] [<b>--mirror-count</b>|<b>-N</b>] [[<b>!</b>]<b>--mirror-index</b>=[<b>+-</b>]<i>MIRROR_INDEX</i> | [<b>!</b>]<b>--mirror-id</b>=[<b>+-</b>]<i>MIRROR_ID</i>] [<b>--verbose</b>|<b>-v</b>] [<b>--yaml</b>|<b>-y</b>] [<b>--no-follow</b>] <i>FILENAME</i>|<i>DIRECTORY</i> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs getstripe</b> is used to list the layout/striping information for a given filename or directory tree. By default the stripe_count, stripe_size, stripe_offset, and allocated OST objects for each file will be shown. If you only want specific layout information to be printed, then the <b>--stripe-count</b>, <b>--stripe-size</b>, <b>--extension-size</b>, <b>--stripe-index</b>, <b>--layout</b>, <b>--fid</b>, <b>--generation</b>, <b>--component-id</b>, <b>--component-flags</b>, <b>--component-count</b>, <b>--component-start</b>, <b>--component-end</b>, <b>--pool</b> or <b>--mirror-index</b> or <b>--mirror-id</b> options, or equivalent single-character options, can be used without an argument to return only the specified field(s).</p>
<p>You can limit the displayed content to one or more specific components or mirror of a composite file layout by specifying the matching parameter(s) for the <b>--component-id</b>, <b>--component-flags</b>, <b>--component-start</b>, <b>--component-end</b>, <b>--mirror-index</b>, or <b>--mirror-id</b>, or their single-character options. For single-character options, the argument must follow the option without a space, and for long options an '<b>=</b>' sign must be used.</p>
<p>The default behavior when a directory is specified is to list the striping information for all files within the specified directory (like '<b>ls -l</b> <i>DIRECTORY</i>').</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--component-count</b>, <b>--comp-count</b></dt> 
<dd>Print only the number of components in the file's layout.</dd> 
<dt><b>-E</b>, <b>--component-end</b>, <b>--comp-end</b>[[<b>+-</b>]<b><i>END_OFFSET</i></b><i>[</i><b><i>KMGTPE</i></b><i>]]</i></dt> 
<dd>Print only the component end offset (in bytes) for the component(s). If the component <i>end</i> offset is specified (with optional suffix for SI units), print only the attributes of the component(s) with the given end offset. If <b>+</b><i>END_OFFSET</i> or <b>-</b><i>END_OFFSET</i> is used, print components with respectively a larger or smaller <i>END_OFFSET</i> offset.</dd> 
<dt><b>--component-flags</b>, <b>--comp-flags</b>[<b>^</b>]<b><i>COMP_FLAG</i></b><i>,...</i></dt> 
<dd>Print only the component flags. If <i>COMP_FLAG</i> is specified, print only components matching the specified <i>COMP_FLAG</i> set. If <b>^</b><i>COMP_FLAG</i> is used, print only components not matching <i>COMP_FLAG</i>. Multiple flags may be specified, separated by commas. Valid flag names are:</dd>
</dl> <dl> 
<dt><b>init</b></dt> 
<dd>Component has been initialized (has allocated OST objects).</dd> 
<dt><b>stale</b></dt> 
<dd>Replicated (mirrored) components that do not have up-to-date data. Stale components will not be used for read or write operations, and need to be resynched using <b>lfs mirror resync</b> before they can be accessed again.</dd> 
<dt><b>prefer</b></dt> 
<dd>Replicated (mirrored) components that are preferred for read or write. For example, because they are located on SSD-based OSTs, or are more local on the network to clients.</dd> 
<dt><b>prefrd</b></dt> 
<dd>Replicated (mirrored) components that are preferred for read.</dd> 
<dt><b>prefwr</b></dt> 
<dd>Replicated (mirrored) components that are preferred for write.</dd> 
<dt><b>nosync</b></dt> 
<dd>Replicated (mirrored) components that do not resync using <b>lfs mirror resync</b>. Files with the <b>nosync</b> flag will also print the timestamp when the flag was set on the replica.</dd>
</dl> <dl> 
<dt><b>-I</b>, <b>--component-id</b>, <b>--comp-id</b>[<b><i>COMP_ID</i></b><i>]</i></dt> 
<dd>Print only the component COMP_ID number for the component(s). The file-unique component COMP_ID is assigned as each component is created, and is not re-used. The COMP_ID is <b>not</b> necessarily related to the offset of the component within the file, in particular since replicated file layouts may have overlapping extents. If <i>COMP_ID</i> is specified, then print only the fields for the matching component.</dd> 
<dt><b>--component-start</b>, <b>--comp-start</b>[<b>+-</b>]<b><i>START_OFFSET</i></b><i>[</i><b><i>KMGTPE</i></b><i>]</i></dt> 
<dd>Print only the component start offset (in bytes) for the component(s). If the component <i>START_OFFSET</i> offset is specified (with optional suffix for SI units), print only the attributes of the component(s) with the given starting offset. If <b>+</b><i>START_OFFSET</i> or <b>-</b><i>START_OFFSET</i> is used, print components with respectively a larger or smaller <i>START_OFFSET</i> offset.</dd> 
<dt><b>-D</b>, <b>--default</b></dt> 
<dd>Show the default layout used when creating new files in the specified directory.</dd> 
<dt><b>-d</b>, <b>--directory</b></dt> 
<dd>Get striping information for only the specified directory, like '<b>ls -d</b>'.</dd> 
<dt><b>-F</b>, <b>--fid</b></dt> 
<dd>Show only the 128-bit unique Lustre File Identifier (FID).</dd> 
<dt><b>-g</b>, <b>--generation</b></dt> 
<dd>Print only the layout generation number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>--hex-idx</b></dt> 
<dd>Print OST and MDT indexes in hexadecimal rather than decimal.</dd> 
<dt><b>--layout</b></dt> 
<dd>Show only the file layout, which is one of:</dd>
</dl> <dl> 
<dt><b>bad</b></dt> 
<dd>Files that have an invalid layout and are inaccessible.</dd> 
<dt><b>foreign</b></dt> 
<dd>Files that have a foreign (non-Lustre/free format) component. Such files may be inaccessible without external software integration.</dd> 
<dt><b>hole</b></dt> 
<dd>Files that are missing a data object, possibly due to OST failure and layout reconstruction by LFSCK.</dd> 
<dt><b>mdt</b></dt> 
<dd>Files that store the first data component on the MDT holding the inode.</dd> 
<dt><b>overstriped</b></dt> 
<dd>Files have more than one stripe per OST for improved lock scalability.</dd> 
<dt><b>raid0</b></dt> 
<dd>Traditional Lustre RAID-0 striping format.</dd> 
<dt><b>released</b></dt> 
<dd>HSM-archived files that are not resident in the filesystem.</dd>
</dl> <dl> 
<dt><b>-m</b>, <b>--mdt</b>, <b>--mdt-index</b></dt> 
<dd>Show the MDT index on which the file or directory inode is located.</dd> 
<dt><b>-N</b>, <b>--mirror-count</b></dt> 
<dd>Print the number of mirrors on the file.</dd> 
<dt><b>--mirror-index</b>=[<b>+-</b>]<b><i>MIRROR_INDEX</i></b></dt> 
<dd>Print only the components of <i>MIRROR_INDEX-th</i> mirror, based on the order that the mirror components are stored in the file layout. The <i>MIRROR_INDEX</i> starts at 1. If <b>+</b><i>MIRROR_INDEX</i> or <b>-</b><i>MIRROR_INDEX</i> is used, print components of mirror(s) respectively later or earlier than the <i>MIRROR_INDEX</i>-th mirror.</dd>
</dl> <dl> 
<dt><b>!</b></dt> 
<dd>Negates the meaning. Using + before <i>MIRROR_INDEX</i> means mirror appears 'later than <i>MIRROR_INDEX</i>', - before <i>MIRROR_INDEX</i> means mirror appears 'earlier than <i>MIRROR_INDEX '.</i> If neither is used, it means 'equal to <i>MIRROR_INDEX</i>'.</dd>
</dl> <dl> 
<dt><b>--mirror-id =[ +- ] <i>MIRROR_ID</i></b></dt> 
<dd>Print only the components of the mirror with ID of <i>MIRROR_ID</i>. The mirror IDs are assigned to new mirrors as they are created, but may not be sequential if some mirrors are removed. If <b>+</b><i>MIRROR_ID</i> or <b>-</b><i>MIRROR_ID</i> is used, print components of mirror(s) with respectively a larger or smaller mirror ID of <i>MIRROR_ID</i></dd>
</dl> <dl> 
<dt><b>!</b></dt> 
<dd>Negates the meaning. Using <b>+</b> before <i>MIRROR_ID</i> means mirror with ID 'larger than <i>MIRROR_ID</i>', <b>-</b> before <i>MIRROR_ID</i> means mirror with ID 'smaller than <i>MIRROR_ID</i>'. If neither is used, it means 'equal to <i>MIRROR_ID</i>'.</dd>
</dl> <dl> 
<dt><b>-O</b>, <b>--ost</b> <i>OST_NAME</i></dt> 
<dd>Print only file layouts and OST objects on the specified <i>OST_NAME</i>.</dd> 
<dt><b>-p</b>, <b>--pool</b></dt> 
<dd>Print only the OST pool name on which the file was created.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only allocated objects for each file, not other layout parameters.</dd> 
<dt><b>-R</b>, <b>--raw</b></dt> 
<dd>Print layout information without substituting the filesystem's default values for unspecified fields. If the file layout is not set, 0, 0, and -1 will be printed for the stripe_count, stripe_size, and stripe_offset respectively.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recurse into all subdirectories.</dd> 
<dt><b>-c</b>, <b>--stripe-count</b></dt> 
<dd>Print the number of stripes in the file. For composite files this is the stripe count of the last initialized component.</dd> 
<dt><b>-i</b>, <b>--stripe-index</b></dt> 
<dd>Print the starting OST index for the file layout.</dd> 
<dt><b>-S</b>, <b>--stripe-size</b></dt> 
<dd>Print the stripe size in bytes. For composite files this is the stripe size of the last initialized component.</dd> 
<dt><b>-z</b>, <b>--extension-size</b>, <b>--ext-size</b></dt> 
<dd>Print the extension size in bytes. For composite files this is the extension size of the first extension component.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Also print the layout magic, FID sequence, FID object ID, and FID, in addition to the normally-printed attributes.</dd> 
<dt><b>-y</b>, <b>--yaml</b></dt> 
<dd>Always print the layout in YAML format, rather than only using this format for composite files.</dd> 
<dt><b>--no-follow</b></dt> 
<dd>Print the stripe information of symbolic link itself.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List the detailed object allocation of the given file:</p> <pre><b># lfs getstripe -v /mnt/lustre/file1</b>
</pre> <p>List the detailed information of only component with ID 2 of the given file:</p> <pre><b># lfs getstripe -v -I2 /mnt/lustre/file1</b>
</pre> <p>Print the mirror(s) appearing later than the first mirror in the file:</p> <pre><b># lfs getstripe --mirror-index=+1 /mnt/lustre/file1</b>
</pre> <p>Print the mirror(s) with mirror ID other than 2 in the file:</p> <pre><b># lfs getstripe ! --mirror-id=2 /mnt/lustre/file1</b>
</pre> <p>Print only the component IDs for all the uninitialized components:</p> <pre><b># lfs getstripe --component-flags=^init -I /mnt/lustre/file1</b>
</pre> <p>Print only the component(s) that are instantiated but not stale:</p> <pre><b># lfs getstripe --component-flags=init,^stale -I /mnt/lustre/file1</b>
</pre> <p>List information of components in a file with extent end less than 64MiB:</p> <pre><b># lfs getstripe -E-64M /mnt/lustre/file1</b>
</pre> <p>Print only the component start for the component with ID of 3:</p> <pre><b># lfs getstripe -I3 --component-start /mnt/lustre/file1</b>
</pre> <p>Lists the information of the components of a file in YAML format:</p> <pre><b># lfs getstripe --yaml /mnt/lustre/file1</b>
</pre> <h2>AVAILABILITY</h2>
<p><b>lfs getstripe</b> is part of the <b>lustre</b>(7) filesystem package since release 0.10.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-find</b>(1), <b>lfs-getdirstripe</b>(1), <b>lfs-setstripe</b>(1), <b>lustre</b>(7)</p>
